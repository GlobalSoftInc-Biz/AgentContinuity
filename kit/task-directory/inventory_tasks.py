"""Read local task references in place; save navigation metadata, never messages."""
from pathlib import Path
import collections
import datetime
import json
import re
import sqlite3
from urllib.parse import unquote

ROOT=Path(__file__).resolve().parent
DB=ROOT.parent/'state_5.sqlite'
LINK=re.compile(r'\]\((?:<([^>]+)>|([^\n)]+))\)|path="([A-Za-z]:[^"\n]+)"')

def task_name(t):
    return t['name'] or (t['title'].splitlines() or ['Untitled task'])[0][:120]

def message_texts(t):
    history=ROOT.parent/'thread_history_1.sqlite'
    if history.exists():
        found=False
        with sqlite3.connect(history.as_uri()+'?mode=ro',uri=True) as c:
            for raw,stamp in c.execute("select item_json,created_at_ms from thread_items where thread_id=? and item_type in ('userMessage','agentMessage') order by rollout_ordinal",(t['id'],)):
                found=True
                p=json.loads(raw)
                timestamp=datetime.datetime.fromtimestamp(stamp/1000,datetime.timezone.utc).isoformat()
                if p['type']=='agentMessage':yield p.get('text',''),timestamp
                else:
                    for part in p.get('content',[]):
                        if part.get('type')=='text':yield part.get('text',''),timestamp
        # The projection and rollout can cover different historical portions.
        # The caller deduplicates text without retaining or publishing messages.
    with Path(t['rollout_path']).open(encoding='utf-8') as stream:
        for line in stream:
            event=json.loads(line)
            p=event.get('payload',{})
            if event.get('type')!='response_item' or p.get('type')!='message' or p.get('role') not in {'user','assistant'} or p.get('channel')=='analysis':continue
            for part in p.get('content',[]):
                if part.get('type') in {'input_text','output_text','text'}:yield part.get('text',''),event.get('timestamp','')

def resolve(raw,cwd):
    raw=unquote(raw.strip()).removeprefix('file:///').replace('\\','/')
    raw=raw.split('#',1)[0]
    if raw.startswith('/C:') or raw.startswith('/E:'): raw=raw[1:]
    if re.match(r'^https?://|^codex:',raw,re.I): return None
    if not re.search(r'\.(md|html|pdf)$',raw,re.I): return None
    p=Path(raw) if re.match(r'^[A-Za-z]:/',raw) else Path(cwd)/raw
    try: return p.resolve() if p.is_file() else None
    except (OSError,ValueError): return None

def main():
    assert task_name({'name':None,'title':''})=='Untitled task'
    assert resolve('https://example.com/INDEX.md',ROOT) is None
    overrides=json.loads((ROOT/'workflow-overrides.json').read_text(encoding='utf-8')) if (ROOT/'workflow-overrides.json').exists() else {}
    if not DB.is_file():
        print('No local chat database yet; leaving the starter catalog and map in place.')
        return
    with sqlite3.connect(DB.as_uri()+'?mode=ro',uri=True) as c:
        c.row_factory=sqlite3.Row
        tasks=[dict(r) for r in c.execute('select id,name,title,cwd,source,rollout_path,archived from threads')]
    rows=[]
    child_count=0
    for t in tasks:
        if 'subagent' in t['source'].lower():
            child_count+=1
            continue
        cwd=t['cwd'].removeprefix('\\\\?\\')
        refs={}; count=0; malformed=0; error=None; seen=set()
        try:
            for text,timestamp in message_texts(t):
                if '<environment_context>' in text or '# AGENTS.md instructions' in text:continue
                fingerprint=hash(text)
                if fingerprint in seen:continue
                seen.add(fingerprint)
                count+=1
                for match in LINK.finditer(text):
                    path=resolve(next(v for v in match.groups() if v is not None),cwd)
                    if path and ROOT not in path.parents:
                        key=str(path)
                        if key not in refs:refs[key]={'path':key,'references':0,'last_mentioned':timestamp}
                        refs[key]['references']+=1
                        refs[key]['last_mentioned']=timestamp
        except (OSError,json.JSONDecodeError,sqlite3.Error) as e:error=type(e).__name__
        for raw in overrides.get(t['id'],{}).get('documents',[]):
            path=resolve(raw,cwd)
            if path:
                refs.setdefault(str(path),{'path':str(path),'references':0,'last_mentioned':''})['curated']=True
        docs=sorted(refs.values(),key=lambda d:(d.get('curated',False),'index' in Path(d['path']).stem.lower() or 'runbook' in Path(d['path']).stem.lower(),d['last_mentioned'],d['references']),reverse=True)
        for d in docs:
            d['heading']=Path(d['path']).name
            if Path(d['path']).suffix.lower()=='.md':
                try:
                    with Path(d['path']).open(encoding='utf-8-sig',errors='replace') as f:
                        for _ in range(15):
                            line=f.readline()
                            if line.startswith('# '):d['heading']=line[2:].strip();break
                except OSError:pass
        rows.append({'id':t['id'],'title':task_name(t),'topics':overrides.get(t['id'],{}).get('topics',[]),'cwd':cwd,'archived':bool(t['archived']),'messages_scanned':count,'malformed_lines':malformed,'error':error,'documents':docs})
    result={'checked_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'root_tasks':len(rows),'subagent_tasks_separate':child_count,'read_errors':sum(bool(r['error']) for r in rows),'tasks':rows}
    catalog=['# Complete available task-title catalog','','Local metadata, separated into main and delegated tasks. These are discovery links, not a content audit. Use the curated workflow pages and document map for context. Cloud-only titles are limited to the app snapshot.','']
    for child in (False,True):
        catalog.extend(['','## '+('Delegated research and subtasks' if child else 'Main local tasks'),''])
        for t in sorted(tasks,key=lambda x:(x['name'] or x['title']).lower()):
            if ('subagent' in t['source'].lower()) != child:continue
            name=task_name(t).replace('[','(').replace(']',')')
            suffix=''
            if child:
                try:
                    parent=json.loads(t['source'])['subagent']['thread_spawn']['parent_thread_id']
                    suffix=' — [parent task](codex://threads/'+parent+')'
                except (ValueError,KeyError,TypeError):pass
            catalog.append('- ['+name+'](codex://threads/'+t['id']+')'+suffix)
    app_file=ROOT/'app-task-links.json'
    if app_file.exists():
        known={t['id'] for t in tasks}
        other=[t for t in json.loads(app_file.read_text(encoding='utf-8')) if t['id'] not in known]
        catalog.extend(['','## Other app tasks from the recent/pinned snapshot',''])
        for t in other:
            name=t['title'].replace('[','(').replace(']',')')
            catalog.append('- ['+name+'](codex://threads/'+t['id']+') — metadata only')
        result['catalog_total']=len(tasks)+len(other)
    (ROOT/'TASK-CATALOG.md').write_text('\n'.join(catalog)+'\n',encoding='utf-8')
    (ROOT/'task-document-map.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    groups=collections.defaultdict(list)
    for r in rows:groups[r['cwd']].append(r)
    lines=['# Task-to-document map','','This map scans existing local user/assistant references in place and links documents that still exist. It does not copy messages. This is reference evidence, not a semantic audit or current completion claim. Chat titles remain verbatim; document headings help expose additional topics inside mixed-purpose tasks. Relative links are resolved against the recorded task directory; unresolved or relocated links are not silently guessed.','',f"Reviewed {len(rows)} non-subagent local tasks; {child_count} delegated tasks kept separate; {result['read_errors']} read errors. Snapshot: {result['checked_utc']}.",'','Each task shows up to eight prioritized index/runbook/document links. The complete reference metadata is in task-document-map.json. Use Ctrl+F for topics or titles.']
    for cwd,items in sorted(groups.items()):
        lines.extend(['','## '+cwd,''])
        for r in sorted(items,key=lambda x:x['title'].lower()):
            title=r['title'].replace('[','(').replace(']',')')
            lines.extend(['','### '+title,'',f"[Open task](codex://threads/{r['id']}) · {len(r['documents'])} existing document references · "+('Archived task' if r['archived'] else 'Not archived'),''])
            if r['topics']:lines.extend(['Topics: '+ '; '.join(r['topics'])+'.',''])
            if not r['documents']:lines.append('No currently resolvable document link found in the scanned message references. This does not prove documentation does not exist; consult the task and project index.')
            for d in r['documents'][:8]:
                label=d['heading'].replace('[','(').replace(']',')').replace('|','/')
                lines.append('- ['+label+'](<'+d['path'].replace('\\','/')+'>)')
    (ROOT/'TASK-DOCUMENT-MAP.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='tasks'}))

if __name__=='__main__':main()

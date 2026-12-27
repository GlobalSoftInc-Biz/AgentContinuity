"""Build the desktop guide from its Markdown sources and validate local links."""
from pathlib import Path
from html import escape
from urllib.parse import unquote
import re
import json
import markdown

ROOT = Path(__file__).resolve().parent
STYLE = '''body{font:17px/1.65 Segoe UI,sans-serif;color:#193047;background:#f3f6fa;margin:0}main{max-width:1180px;margin:auto;padding:32px}h1{font-size:36px;line-height:1.2}h2{margin-top:36px}a{color:#075eb3}nav{background:#15344c;color:white;padding:18px 32px}nav a{color:white;margin-right:24px}table{border-collapse:collapse;width:100%;background:white}td,th{padding:14px;text-align:left;border-bottom:1px solid #dce4ee;vertical-align:top}th{background:#e5edf6}code{overflow-wrap:anywhere}p,li{max-width:1050px}td{overflow-wrap:anywhere}footer{margin-top:40px;color:#526579}@media(max-width:750px){main{padding:16px}table{display:block;overflow-x:auto}h1{font-size:28px}}'''

def link_target(href, errors):
    href = unquote(href)
    if re.match(r'^[A-Za-z]:[/\\]', href):
        path_part, _, anchor = href.partition('#')
        target = Path(path_part)
        if not target.exists():
            errors.append(str(target))
        return target.as_uri() + ('#' + anchor if anchor else '')
    if ':' in href or href.startswith('#'):
        return href
    name, _, anchor = href.partition('#')
    target = ROOT / name
    if name and not target.exists():
        errors.append(str(target))
    if target.suffix == '.md' and target.parent == ROOT:
        return target.with_suffix('.html').name + ('#' + anchor if anchor else '')
    return href

def main():
    errors = []
    assert link_target('INDEX.md', errors) == 'INDEX.html'
    assert link_target('codex://threads/example', errors) == 'codex://threads/example'
    for source in sorted(ROOT.glob('*.md')):
        body = markdown.markdown(source.read_text(encoding='utf-8'), extensions=['tables','fenced_code'])
        body = re.sub(r'href="([^"]*)"', lambda m: 'href="' + escape(link_target(m[1], errors), quote=True) + '"', body)
        page = '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>' + escape(source.stem) + ' — AgentContinuity</title><style>' + STYLE + '</style><nav><a href="INDEX.html">AgentContinuity</a><a href="SEARCH.html">Search</a><a href="TASK-CATALOG.html">Task catalog</a><a href="WORKING-METHOD.html">Working method</a></nav><main>' + body + '<footer>Personal local guide · Markdown is the maintained source · Use Ctrl+F to search this page.</footer></main></html>'
        source.with_suffix('.html').write_text(page, encoding='utf-8')
    inventory=ROOT/'task-document-map.json'
    if inventory.exists():
        data=json.loads(inventory.read_text(encoding='utf-8'))
        for task in data['tasks']:
            for document in task['documents']:
                document['url']=Path(document['path']).as_uri()
        pages = [
            {"title": p.stem.replace("-", " ").title(), "page": p.with_suffix(".html").name,
             "cwd": "Guide", "summary": p.read_text(encoding="utf-8"), "documents": []}
            for p in sorted(ROOT.glob("*.md"))
        ]
        payload=json.dumps(pages + data['tasks'],ensure_ascii=False).replace('<','\\u003c')
        search='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Find a task — AgentContinuity</title><style>'''+STYLE+'''input{font:inherit;padding:14px;width:90%;border:2px solid #9ab1c7;border-radius:8px}article{background:white;border:1px solid #dce4ee;padding:20px;margin:18px 0;border-radius:10px}article h2{margin:0;font-size:22px}.muted{color:#526579;font-size:14px}li{overflow-wrap:anywhere}</style><nav><a href="INDEX.html">AgentContinuity</a><a href="PROJECTS.html">Projects</a><a href="TASK-CATALOG.html">Older title catalog</a></nav><main><h1>Find a task or document</h1><p>Search your guide, projects and optional task inventory. Try <b>decision</b>, <b>project</b> or <b>runbook</b>.</p><label for="q">What are you looking for?</label><p><input id="q" type="search" placeholder="Search all local records…" autofocus></p><p id="count" aria-live="polite"></p><p class="muted">Open a record to check its current status.</p><div id="results"></div><noscript>Use <a href="TASK-DOCUMENT-MAP.html">the static document map</a> and Ctrl+F.</noscript></main><script id="task-data" type="application/json">'''+payload+'''</script><script>
const tasks=JSON.parse(document.getElementById('task-data').textContent);
const field=document.getElementById('q'), results=document.getElementById('results');
function el(tag,text,parent){const n=document.createElement(tag);if(text)n.textContent=text;if(parent)parent.appendChild(n);return n;}
function render(){const terms=field.value.toLowerCase().trim().split(/\\s+/).filter(Boolean);results.replaceChildren();let count=0;
for(const task of tasks){const hay=[task.title,task.cwd,task.summary||"",...(task.topics||[]),...task.documents.map(d=>d.heading+' '+d.path)].join(' ').toLowerCase();if(!terms.every(t=>hay.includes(t)))continue;count++;const card=el('article','',results);const h=el('h2','',card), a=el('a',task.title,h);a.href=task.page||('codex://threads/'+task.id);if(task.page){el('p',task.summary.replace(/^#.*?\\n/,'').trim().slice(0,160),card);continue;}if(task.topics&&task.topics.length)el('p',task.topics.join(' · '),card);el('p',task.cwd,card).className='muted';
const ordered=[...task.documents].sort((a,b)=>terms.filter(t=>(b.heading+' '+b.path).toLowerCase().includes(t)).length-terms.filter(t=>(a.heading+' '+a.path).toLowerCase().includes(t)).length);
if(!ordered.length){el('p','No resolvable document reference found; open the task or project guide.',card);continue;}
const list=el('ul','',card);for(const d of ordered.slice(0,8)){const li=el('li','',list),link=el('a',d.heading,li);link.href=d.url;link.title=d.path;}
if(ordered.length>8){const more=el('details','',card);el('summary','Show '+(ordered.length-8)+' more document references',more);const extra=el('ul','',more);for(const d of ordered.slice(8)){const li=el('li','',extra),link=el('a',d.heading,li);link.href=d.url;link.title=d.path;}}
}document.getElementById('count').textContent=count+' of '+tasks.length+' local records';}
field.addEventListener('input',render);render();
</script></html>'''
        (ROOT/'SEARCH.html').write_text(search,encoding='utf-8')
    errors=[e for e in errors if not Path(e).exists()]
    if errors:
        raise SystemExit('Missing local links:\n' + '\n'.join(sorted(set(errors))))
    print('Built guide; all linked local paths exist.')

if __name__ == '__main__':
    main()

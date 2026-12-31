"""Validate the portable spec and refresh its domain index and Mermaid graph."""
from pathlib import Path
from graphlib import TopologicalSorter
import re

root = Path(__file__).resolve().parent.parent
graph, docs = {}, {}
for file in sorted(root.glob('*/*.md')):
    if file.parent.name == 'research':
        continue
    content = file.read_text()
    match = re.match(r'---\nid: (.+)\ndomain: (.+)\ndepends_on: \[(.*)\]\nproduces: \[(.+)\]\n---', content)
    assert match, file
    node, domain, deps, out = match.groups()
    assert node == domain + '.' + file.stem and domain == file.parent.name and node not in graph, node
    graph[node] = [d.strip() for d in deps.split(',')] if deps else []
    assert len(set(graph[node])) == len(graph[node]), node
    docs[node] = file.relative_to(root), out
order = list(TopologicalSorter(graph).static_order())
assert set(graph) == set(order), set(order) - set(graph)
readme = root / 'README.md'
existing = readme.read_text()
prefix = existing.split('| Domain specification |')[0].rstrip()
suffix = existing.split('## Completion\n', 1)[1]
lines = [prefix, '', '| Domain specification | Delivers |', '|---|---|']
ids = {node: f'N{index}' for index, node in enumerate(order)}
for node in order:
    file, output = docs[node]
    lines.append(f'| [{node}]({file}) | {output} |')
fence = chr(96)*3
lines.extend(['', '## Dependency graph', '', fence + 'mermaid', 'flowchart TD'])
for node in order:
    lines.append(f'  {ids[node]}["{node}"]')
for node in order:
    for dep in graph[node]:
        lines.append(f'  {ids[dep]} --> {ids[node]}')
lines.extend([fence, '', '## Completion\n' + suffix])
body = '\n'.join(lines)
names = dict(re.findall(r'(N\d+)\["([^"]+)"\]', body))
assert set(graph) == set(names.values())
assert {(names[a], names[b]) for a,b in re.findall(r'(N\d+) --> (N\d+)',body)} == {(a,b) for b in graph for a in graph[b]}
core = [*root.glob('*.md'), *(root / path for path, output in docs.values())]
files = core + list(root.glob('research/notes/*.md'))
for file in files:
    text = body if file == readme else file.read_text()
    assert text.strip() and text.count('~~~') % 2 == 0 and 'TBD' not in text, file
    for url in re.findall(r'\]\(([^)]+)\)',text):
        assert url.startswith('https://') or (file.parent / url.split('#')[0]).is_file(), (file,url)
if body != existing:
    readme.write_text(body)
print(len(core), 'core docs,', sum(len(p.read_text().split()) for p in core),'core words,',len(graph),'nodes,',sum(map(len,graph.values())),'edges,',len(files)-len(core),'source notes.')

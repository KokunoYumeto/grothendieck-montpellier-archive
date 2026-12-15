"""Fresh constant-diagram cylinder check from the three source transition definitions.

Root wrote this before opening the original check_cone_transitions.py.
An undirected occurrence graph and breadth-first traversal compute the colimit
of every cell dimension. This is a finite control, not the all-diagram proof.
"""
from collections import defaultdict, deque
from pathlib import Path
import datetime, hashlib, json, math

def subsets(mask, nonempty=False):
    sub = mask
    while True:
        if sub or not nonempty:
            yield sub
        if sub == 0:
            break
        sub = (sub - 1) & mask

def check(n, prefix):
    allbits = (1 << n) - 1
    objects = []
    for e in subsets(allbits, True):
        last = 1 << (e.bit_length() - 1)
        for d in subsets(e ^ last):
            objects.append((e, d, d | last))
    graph = {}
    for e, d, selected in objects:
        for cell in subsets(selected, True):
            graph[e, d, cell] = set()
    def arrow(source, target, face):
        e, d = source; f, h = target
        for cell in subsets(face, True):
            a, b = (e, d, cell), (f, h, cell)
            graph[a].add(b); graph[b].add(a)
    for e, d, selected in objects:
        last = 1 << (e.bit_length() - 1)
        # Enlarge the chosen cut set inside this same flag.
        for extra in subsets((e ^ last) ^ d):
            arrow((e, d), (e, d | extra), selected)
        # Restrict the coefficient flag to its selected vertices.
        arrow((e, d), (selected, selected ^ last), selected)
        if prefix:
            for a in range(n):
                bit = 1 << a
                if d & bit:
                    lower = (1 << a) - 1
                    ep, dp = e & ((1 << (a+1))-1), d & lower
                    arrow((ep, dp), (e, d), dp | bit)
    classes = {}
    counts = defaultdict(int)
    representatives = []
    for start in graph:
        if start in classes:
            continue
        index = len(representatives); representatives.append(start)
        queue = deque([start]); classes[start] = index
        while queue:
            x = queue.popleft()
            assert x[2] == start[2]
            for y in graph[x]:
                if y not in classes:
                    classes[y] = index; queue.append(y)
        counts[start[2].bit_count()-1] += 1
    vertices = {j for j, x in enumerate(representatives) if x[2].bit_count()==1}
    edges = defaultdict(set)
    for (e, d, cell), j in classes.items():
        if cell.bit_count()==2:
            ends = [classes[e,d,1<<a] for a in range(n) if cell & (1<<a)]
            edges[ends[0]].add(ends[1]); edges[ends[1]].add(ends[0])
    unseen = set(vertices); components = 0
    while unseen:
        components += 1
        q = [unseen.pop()]
        while q:
            for v in edges[q.pop()]:
                if v in unseen:
                    unseen.remove(v); q.append(v)
    values = [counts[k] for k in range(n)]
    if prefix:
        assert values == [math.comb(n,k+1) for k in range(n)]
        assert components == int(n>0)
    return dict(chain_vertices=n, prefix_maps=prefix,
                cells_by_dimension=values, components=components,
                occurrence_nodes=len(graph), cylinder_objects=len(objects))

if __name__ == '__main__':
    root = Path(__file__).resolve().parents[1]
    result = {'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
      'author':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; root',
      'exposure':'C_sections C1.03 definitions and the published expected controls read. Original check_cone_transitions.py not opened before this fresh program and run.',
      'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      'full':[check(n,True) for n in range(7)], 'failed_control':check(2,False)}
    assert result['failed_control']['cells_by_dimension']==[3,1]
    assert result['failed_control']['components']==2
    dest=root/'records/cylinders_moduli/FRESH_CONSTANT_CYLINDER_CHECK.json'
    dest.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

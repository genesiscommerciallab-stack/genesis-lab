import json, sys

def validate(graph):
    nodes = graph['nodes']
    start = graph['start']
    seen = set()
    todo = [start] if start in nodes else []
    while todo:
        node = todo.pop()
        if node not in seen:
            seen.add(node)
            todo.extend(target for target in nodes[node] if target in nodes)
    return dict(broken_links=[[node, target] for node in nodes for target in nodes[node] if target not in nodes], unreachable=sorted(set(nodes)-seen), invalid_start=start not in nodes, reachable_endings=sorted(node for node in seen if not nodes[node]))

if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf-8') as source:
        print(json.dumps(validate(json.load(source)), indent=2))

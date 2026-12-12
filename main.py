import os


def main():
    input_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = next(name for name in os.listdir(input_dir) if name.endswith('.in'))
    with open(os.path.join(input_dir, name), 'rb') as f:
        values = list(map(int, f.read().split()))
    n = values[0]
    edges = []
    append = edges.append
    for i in range(2, len(values), 3):
        u = values[i]
        v = values[i + 1]
        if u != v:
            append((values[i + 2] << 32) | (u << 16) | v)
    del values
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    remaining = n - 1
    for edge in edges:
        u = (edge >> 16) & 65535
        v = edge & 65535
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        if u != v:
            if size[u] < size[v]:
                u, v = v, u
            parent[v] = u
            size[u] += size[v]
            total += edge >> 32
            remaining -= 1
            if remaining == 0:
                break
    if remaining:
        total = -1
    with open(os.path.join(output_dir, name[:-3] + '.out'), 'w') as f:
        f.write(str(total) + '\n')


if __name__ == '__main__':
    main()

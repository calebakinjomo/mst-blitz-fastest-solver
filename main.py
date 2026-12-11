import os


def main():
    names = os.listdir('/input')
    name = names[0]
    for cand in names:
        if cand.endswith('.in'):
            name = cand
            break
    with open('/input/' + name, 'rb') as f:
        data = f.read().split()
    n = int(data[0])
    m = int(data[1])
    if m < n - 1:
        ans = -1
    else:
        us = list(map(int, data[2::3]))
        vs = list(map(int, data[3::3]))
        ws = list(map(int, data[4::3]))
        order = sorted(range(m), key=ws.__getitem__)
        # Union-find in one list: parent[x] < 0 means x is a root and
        # -parent[x] is its tree size; otherwise parent[x] is x's parent.
        # One list instead of parent + size saves a list lookup per union.
        parent = [-1] * n
        total = 0
        taken = 0
        need = n - 1
        for i in order:
            u = us[i]
            v = vs[i]
            if u == v:
                continue
            pu = parent[u]
            while pu >= 0:
                gpu = parent[pu]
                if gpu >= 0:
                    parent[u] = gpu
                u = pu
                pu = gpu
            pv = parent[v]
            while pv >= 0:
                gpv = parent[pv]
                if gpv >= 0:
                    parent[v] = gpv
                v = pv
                pv = gpv
            if u != v:
                if parent[u] > parent[v]:
                    u, v = v, u
                parent[u] += parent[v]
                parent[v] = u
                total += ws[i]
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + name[:-3] + '.out', 'w') as f:
        f.write(str(ans) + '\n')


main()

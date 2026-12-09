import os
from heapq import heappop, heappush


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]
    adj = [[] for _ in range(n)]
    p = 3
    for _ in range(m):
        u = nums[p]; v = nums[p + 1]; w = nums[p + 2]; p += 3
        if u != v:
            adj[u].append((v, w))
    # group query indices by source: one Dijkstra per distinct source
    by_src = {}
    for i in range(q):
        s = nums[p]; t = nums[p + 1]; p += 2
        by_src.setdefault(s, []).append((t, i))
    ans = ["-1"] * q
    dist = [0] * n
    stamp = [0] * n
    cur = 0
    for s, targets in by_src.items():
        need = {}
        for t, i in targets:
            if t == s:
                ans[i] = "0"
            else:
                need.setdefault(t, []).append(i)
        if not need:
            continue
        cur += 1
        dist[s] = 0
        stamp[s] = cur
        heap = [(0, s)]
        remaining = len(need)
        while heap:
            d, u = heappop(heap)
            if stamp[u] != cur or d != dist[u]:
                continue
            idxs = need.pop(u, None)
            if idxs is not None:
                sd = str(d)
                for i in idxs:
                    ans[i] = sd
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = d + w
                if stamp[v] != cur or nd < dist[v]:
                    stamp[v] = cur
                    dist[v] = nd
                    heappush(heap, (nd, v))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()

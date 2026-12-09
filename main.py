import gc
import os
from heapq import heappop, heappush


def main() -> None:
    gc.disable()

    in_dir = os.environ.get("SPB_INPUT_DIR", "/input")
    out_dir = os.environ.get("SPB_OUTPUT_DIR", "/output")

    in_name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            in_name = entry
            break
    if in_name is None:
        in_name = os.listdir(in_dir)[0]

    in_path = os.path.join(in_dir, in_name)
    out_name = in_name[:-3] + ".out" if in_name.endswith(".in") else in_name + ".out"
    out_path = os.path.join(out_dir, out_name)

    with open(in_path, "rb") as f:
        nums = list(map(int, f.read().split()))

    n = nums[0]
    m = nums[1]
    edge_end = 3 + 3 * m
    qs = nums[edge_end::2]
    qt = nums[edge_end + 1 :: 2]

    if m == 0:
        out_bytes = (
            "\n".join("0" if s == t else "-1" for s, t in zip(qs, qt)) + "\n"
        ).encode("ascii")
    else:
        shift = n.bit_length()
        mask = (1 << shift) - 1

        adj = [[] for _ in range(n)]
        for u, v, w in zip(
            nums[3:edge_end:3], nums[4:edge_end:3], nums[5:edge_end:3]
        ):
            if u != v:
                adj[u].append((w << shift) + v)

        by_src = {}
        for s, t in zip(qs, qt):
            ts = by_src.get(s)
            if ts is None:
                by_src[s] = {t}
            else:
                ts.add(t)

        results = [None] * n
        run_sources = []

        # Handle trivial sources before Dijkstra:
        # (1) every queried target equals the source -> answer 0
        # (2) source has no outgoing edges to other nodes -> 0 for self, -1 for others
        for s, targets in by_src.items():
            has_self = s in targets
            if has_self:
                if len(targets) == 1:
                    results[s] = {s: "0"}
                    continue
                targets.discard(s)
            if not adj[s]:
                results[s] = {s: "0"} if has_self else {}
                continue
            run_sources.append((s, targets, has_self))

        if run_sources:
            inf = 1 << 100
            dist = [inf] * n
            touched = []
            touched_append = touched.append
            src_rem = len(run_sources)

            for s, targets, has_self in run_sources:
                src_rem -= 1
                if touched:
                    for x in touched:
                        dist[x] = inf
                    touched.clear()

                dist[s] = s
                pq = [s]
                rem = len(targets)

                if src_rem:
                    touched_append(s)
                    if rem == 1:
                        t0 = next(iter(targets))
                        while pq:
                            du = heappop(pq)
                            u = du & mask
                            if du != dist[u]:
                                continue
                            if u == t0:
                                break
                            ds = du - u
                            for vw in adj[u]:
                                ndv = ds + vw
                                v = vw & mask
                                if ndv < dist[v]:
                                    dist[v] = ndv
                                    touched_append(v)
                                    heappush(pq, ndv)
                    else:
                        while pq:
                            du = heappop(pq)
                            u = du & mask
                            if du != dist[u]:
                                continue
                            if u in targets:
                                rem -= 1
                                if not rem:
                                    break
                            ds = du - u
                            for vw in adj[u]:
                                ndv = ds + vw
                                v = vw & mask
                                if ndv < dist[v]:
                                    dist[v] = ndv
                                    touched_append(v)
                                    heappush(pq, ndv)
                else:
                    if rem == 1:
                        t0 = next(iter(targets))
                        while pq:
                            du = heappop(pq)
                            u = du & mask
                            if du != dist[u]:
                                continue
                            if u == t0:
                                break
                            ds = du - u
                            for vw in adj[u]:
                                ndv = ds + vw
                                v = vw & mask
                                if ndv < dist[v]:
                                    dist[v] = ndv
                                    heappush(pq, ndv)
                    else:
                        while pq:
                            du = heappop(pq)
                            u = du & mask
                            if du != dist[u]:
                                continue
                            if u in targets:
                                rem -= 1
                                if not rem:
                                    break
                            ds = du - u
                            for vw in adj[u]:
                                ndv = ds + vw
                                v = vw & mask
                                if ndv < dist[v]:
                                    dist[v] = ndv
                                    heappush(pq, ndv)

                res_s = {
                    t: str(dist[t] >> shift)
                    for t in targets
                    if dist[t] is not inf
                }
                if has_self:
                    res_s[s] = "0"
                results[s] = res_s

        out_bytes = (
            "\n".join(results[s].get(t, "-1") for s, t in zip(qs, qt)) + "\n"
        ).encode("ascii")

    try:
        with open(out_path, "wb") as f:
            f.write(out_bytes)
    except FileNotFoundError:
        os.makedirs(out_dir, exist_ok=True)
        with open(out_path, "wb") as f:
            f.write(out_bytes)


if __name__ == "__main__":
    main()

"""0/1 knapsack solver for make.fun Knapsack Blitz.

Reads one batch from /input/<id>.in, writes one answer per case to
/output/<id>.out. Exact, stdlib only. Per case it picks the cheapest
exact method among: all-fit sum, meet-in-the-middle (n <= 30),
DP over capacities (n*W small) and DP over values (n*total value small).
"""

import os
import sys


def solve_capacity(items, W):
    """DP over capacities. items: list of (weight, value)."""
    dp = [0] * (W + 1)
    for w, v in items:
        # dp[c] = max(dp[c], dp[c-w]+v) for c >= w; list comps run in C
        shifted = [x + v for x in dp[:W + 1 - w]]
        dp[w:] = [a if a >= b else b for a, b in zip(dp[w:], shifted)]
    return dp[W]


def solve_value(items, W, total_v):
    """DP over values: dp[v] = min weight achieving value v."""
    INF = float("inf")
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    for w, v in items:
        # dp[s] = min(dp[s], dp[s-v]+w) for s >= v; list comps run in C
        shifted = [x + w for x in dp[:total_v + 1 - v]]
        dp[v:] = [a if a <= b else b for a, b in zip(dp[v:], shifted)]
    best = 0
    for s in range(total_v, -1, -1):
        if dp[s] <= W:
            best = s
            break
    return best


def solve_mitm(items, W):
    """Meet in the middle for n <= 30."""
    from bisect import bisect_right

    n = len(items)
    half = n // 2
    left = items[:half]
    right = items[half:]

    def subsets(part):
        res = [(0, 0)]
        for w, v in part:
            res += [(sw + w, sv + v) for sw, sv in res
                    if sw + w <= W]
        # keep only Pareto-optimal (weight asc, value strictly increasing)
        res.sort()
        pruned = []
        best_v = -1
        for sw, sv in res:
            if sv > best_v:
                pruned.append((sw, sv))
                best_v = sv
        return pruned

    L = subsets(left)
    R = subsets(right)
    r_weights = [w for w, _ in R]
    r_values = [v for _, v in R]
    best = 0
    for w, v in L:
        rem = W - w
        i = bisect_right(r_weights, rem) - 1
        if i >= 0:
            tot = v + r_values[i]
            if tot > best:
                best = tot
    return best


def solve_pareto(items, W):
    """Fallback: Pareto frontier of (weight, value) pairs."""
    frontier = [(0, 0)]
    for w, v in items:
        merged = []
        new = []
        for sw, sv in frontier:
            nw = sw + w
            if nw <= W:
                new.append((nw, sv + v))
        # merge frontier + new, keep nondominated
        both = sorted(frontier + new)
        pruned = []
        best_v = -1
        for sw, sv in both:
            if sv > best_v:
                pruned.append((sw, sv))
                best_v = sv
        frontier = pruned
    return frontier[-1][1] if frontier else 0


def solve_case(items, W):
    # keep only usable items with positive value (value 0 never helps)
    usable = [(w, v) for w, v in items if w <= W and v > 0]
    if not usable or W == 0:
        return 0
    total_w = 0
    total_v = 0
    for w, v in usable:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v
    n = len(usable)
    cost_cap = n * W
    cost_val = n * total_v
    if n <= 30 and min(cost_cap, cost_val) > 200000:
        return solve_mitm(usable, W)
    if cost_cap <= 2000000 and cost_cap <= cost_val:
        return solve_capacity(usable, W)
    if cost_val <= 2000000:
        return solve_value(usable, W, total_v)
    if n <= 30:
        return solve_mitm(usable, W)
    return solve_pareto(usable, W)


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = os.listdir(in_dir)
    in_path = os.path.join(in_dir, names[0])
    with open(in_path, "r") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    pos = 0
    t = nums[pos]
    pos += 1
    out_lines = []
    for _ in range(t):
        n = nums[pos]
        W = nums[pos + 1]
        pos += 2
        items = []
        for _ in range(n):
            items.append((nums[pos], nums[pos + 1]))
            pos += 2
        out_lines.append(str(solve_case(items, W)))
    os.makedirs(out_dir, exist_ok=True)
    stem = os.path.splitext(names[0])[0]
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write("\n".join(out_lines) + "\n")


if __name__ == "__main__":
    main()

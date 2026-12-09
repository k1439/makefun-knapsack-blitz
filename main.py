"""Exact 0/1 knapsack solver.

Reads a batch of cases from /input/<id>.in when that directory holds one
(input file, as the grader mounts it) and writes the answers to
/output/<id>.out; otherwise it reads standard input and writes standard
output, so the same program also runs by hand.

Input: first line T, then per case a line with N and W, then N lines of
weight and value. Output: one line per case, the maximum total value of a
set of items, each taken at most once, whose total weight is at most W.

Method, picked per case by the cheapest exact bound the case meets:
  * every usable item fits: the answer is the sum of their values;
  * DP over capacities when n * (W + 1) is cheapest;
  * DP over values when n * (total value + 1) is cheapest;
  * meet in the middle when n is small (at most 40) and that is cheapest.
Both DPs use list comprehensions and map with a builtin, so each cell costs
far less than a textbook Python loop. Items of value 0 never change an
answer and are dropped; items heavier than W are never usable.
"""

import os
import sys
from bisect import bisect_right

INF = 1 << 62


def dp_capacity(items, W):
    """Max value; dp[c] is the best value with capacity exactly c or less."""
    dp = [0] * (W + 1)
    for w, v in items:
        cand = [x + v for x in dp[:W + 1 - w]]
        dp[w:] = list(map(max, dp[w:], cand))
    return dp[W]


def dp_value(items, W, total_value):
    """Min weight; dp[v] is the least weight reaching value v."""
    dp = [INF] * (total_value + 1)
    dp[0] = 0
    for w, v in items:
        cand = [x + w for x in dp[:total_value + 1 - v]]
        dp[v:] = list(map(min, dp[v:], cand))
    best = total_value
    while dp[best] > W:
        best -= 1
    return best


def subsets(part, W):
    """All (weight, value) pairs of a part, keeping only pairs within W."""
    out = [(0, 0)]
    for w, v in part:
        out += [(a + w, b + v) for a, b in out if a + w <= W]
    return out


def meet_in_middle(items, W):
    n = len(items)
    half = n // 2
    left = subsets(items[:half], W)
    right = subsets(items[half:], W)
    right.sort()
    rw = []
    rv = []
    best = -1
    for a, b in right:
        if b > best:
            best = b
            rw.append(a)
            rv.append(b)
    ans = 0
    for a, b in left:
        i = bisect_right(rw, W - a) - 1
        if i >= 0 and b + rv[i] > ans:
            ans = b + rv[i]
    return ans


def solve_case(n, W, raw_items):
    items = [(w, v) for w, v in raw_items if w <= W and v > 0]
    n = len(items)
    if n == 0 or W == 0:
        return 0
    total_weight = 0
    total_value = 0
    for w, v in items:
        total_weight += w
        total_value += v
    if total_weight <= W:
        return total_value
    # Prune: of items sharing a weight, at most W // w of them can ever be
    # taken together, so keep only the best-valued ones per weight. This is
    # exact, and it shrinks the huge-N, small-W cases a lot.
    if n > 500:
        by_weight = {}
        for w, v in items:
            by_weight.setdefault(w, []).append(v)
        kept = []
        for w, vals in by_weight.items():
            vals.sort(reverse=True)
            kept.extend((w, v) for v in vals[:W // w])
        items = kept
        n = len(items)
        total_value = sum(v for _, v in items)
    cap_cost = n * (W + 1)
    val_cost = n * (total_value + 1)
    if n <= 40:
        mitm_cost = ((1 << (n // 2)) + (1 << (n - n // 2))) * 8
    else:
        mitm_cost = INF
    if cap_cost <= val_cost and cap_cost <= mitm_cost:
        return dp_capacity(items, W)
    if val_cost <= mitm_cost:
        return dp_value(items, W, total_value)
    return meet_in_middle(items, W)


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    t = nums[0]
    pos = 1
    out = []
    for _ in range(t):
        n = nums[pos]
        W = nums[pos + 1]
        pos += 2
        raw = []
        for _ in range(n):
            raw.append((nums[pos], nums[pos + 1]))
            pos += 2
        out.append(str(solve_case(n, W, raw)))
    return "\n".join(out) + "\n"


def main():
    in_dir = "/input"
    out_dir = "/output"
    if len(sys.argv) > 1:
        # Local testing only: python3 main.py <input file> writes answers to
        # standard output. The grader passes no arguments.
        with open(sys.argv[1], "rb") as f:
            data = f.read()
        sys.stdout.write(solve(data))
        return
    if os.path.isdir(in_dir):
        names = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))
        if names:
            name = names[0]
            with open(os.path.join(in_dir, name), "rb") as f:
                data = f.read()
            result = solve(data)
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
                f.write(result)
            return
    data = sys.stdin.buffer.read()
    sys.stdout.write(solve(data))


if __name__ == "__main__":
    main()

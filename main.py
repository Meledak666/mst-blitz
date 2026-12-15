import json
import os


def solve(data):
    nums = json.loads(b"[" + data.replace(b" ", b",").replace(b"\n", b",")[:-1] + b"]")
    n, m = nums[0], nums[1]
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    seen = bytearray(n)
    if m > 6 * n:
        buckets = [[] for _ in range(63)]
        for i in range(2, len(nums), 3):
            u, v, w = nums[i], nums[i + 1], nums[i + 2]
            seen[u] = seen[v] = 1
            buckets[w.bit_length()].append((w << 32) | (u << 16) | v)
        if not all(seen):
            return -1
        seq = (e for b in buckets if b for e in sorted(b))
    else:
        packed = []
        ap = packed.append
        for i in range(2, len(nums), 3):
            u, v, w = nums[i], nums[i + 1], nums[i + 2]
            seen[u] = seen[v] = 1
            ap((w << 32) | (u << 16) | v)
        if not all(seen):
            return -1
        packed.sort()
        seq = packed
    return kruskal(n, seq)


def kruskal(n, seq):
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    for e in seq:
        u = (e >> 16) & 65535
        v = e & 65535
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += e >> 32
            taken += 1
            if taken == n - 1:
                return total
    return -1


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    ans = solve(data)
    os.makedirs("/output", exist_ok=True)
    out = "/output/" + (name[:-3] if name.endswith(".in") else name) + ".out"
    with open(out, "w") as f:
        f.write(str(ans) + "\n")


if __name__ == "__main__":
    main()

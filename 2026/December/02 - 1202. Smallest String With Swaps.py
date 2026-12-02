class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = [-1]*n
        rank = [0] * n

        for i in range(n):
            parent[i] = i

        def find(x):
            if x == parent[x]:
                return x

            parent[x] = find(parent[x])
            return parent[x]

        def union(u,v):
            pu = find(u)
            pv = find(v)

            if rank[pu] > rank[pv]:
                parent[pv] = pu
            elif rank[pv] > rank[pu]:
                parent[pu] = pv
            else:
                parent[pu] = pv
                rank[pv] += 1

        for u,v in pairs:
            union(u,v)

        d = defaultdict(list)

        for i in range(n):
            pi = find(i)
            d[pi].append(i)

        ans = list(s)

        for key in d:
            indices = d[key]

            chars = []

            for i in indices:
                chars.append(s[i])

            chars.sort()
            indices.sort()

            for i in range(len(indices)):
                ans[indices[i]] = chars[i]

        return ''.join(ans)


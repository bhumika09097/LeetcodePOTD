class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = [-1] * n
        rank = [0] * n 
        result = []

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
            elif rank[pu] < rank[pv]:
                parent[pu] = pv
            else:
                parent[pv] = pu
                rank[pu] += 1

        for u,v in requests:
            pu = find(u)
            pv = find(v)

            canbeFriends = True

            for x,y in restrictions:
                px = find(x)
                py = find(y)

                if (pu == px and pv == py) or (pu == py and pv == px):
                    canbeFriends = False
                    break

            if canbeFriends:
                union(u,v)

            result.append(canbeFriends)
        
        return result
            

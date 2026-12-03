from collections import defaultdict
from heapq import heappush, heappop
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        dist = [float('inf')] * (n+1)
        adj = defaultdict(list)

        for s, d, t in times:
            adj[s].append((d,t))

        pq = [(0, k)]
        dist[k] = 0
        visited =set()

        while pq:
            cd, cn = heappop(pq)
            if cn in visited:
                continue
            visited.add(cn)
            if cd > dist[cn]:
                continue  
            for nn, nd in adj[cn]:
                if nn in visited:
                    continue
                if nd + cd > dist[nn]:
                    continue
                dist[nn] = nd + cd
                heappush(pq, (nd+cd, nn))
        min_ = max(dist[1:])
        return min_ if min_ != float('inf') else -1
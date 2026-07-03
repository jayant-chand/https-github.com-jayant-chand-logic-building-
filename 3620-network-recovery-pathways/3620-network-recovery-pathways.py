import heapq
from typing import List

class Solution:
    def findMaxPathScore(self, edges: List[List[int]], online: List[bool], k: int) -> int:
        n = len(online)
        graph = [[] for _ in range(n)]
        
        # Binary search range boundaries
        low = float('inf')
        high = float('-inf')
        
        # Build adjacency list while filtering out edges connected to offline nodes
        for u, v, cost in edges:
            if online[u] and online[v]:
                graph[u].append((v, cost))
                low = min(low, cost)
                high = max(high, cost)
        
        # If no valid edges exist to form a path, return -1 immediately
        if low == float('inf'):
            return -1

        def check(mid: int) -> bool:
            # Dijkstra's tracking minimum cost to reach each node
            dist = [float('inf')] * n
            dist[0] = 0
            
            # Min-heap format: (total_cost, current_node)
            pq = [(0, 0)]
            
            while pq:
                d, u = heapq.heappop(pq)
                
                if d > dist[u]:
                    continue
                if u == n - 1:
                    return d <= k
                    
                for v, cost in graph[u]:
                    # The edge is only valid if its cost is at least the 'mid' threshold
                    if cost >= mid:
                        if dist[u] + cost < dist[v]:
                            dist[v] = dist[u] + cost
                            heapq.heappush(pq, (dist[v], v))
                            
            return dist[n - 1] <= k

        # Binary search for the maximum possible minimum edge cost
        ans = -1
        while low <= high:
            mid = (low + high) // 2
            if check(mid):
                ans = mid
                low = mid + 1  # Try a higher threshold
            else:
                high = mid - 1 # Lower the threshold
                
        return ans

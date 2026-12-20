class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        """
        n = nodes
        directed graph

        labeled 1 - n

        given times

        u_i = src
        v_i = nei 
        t_i = time

        k is the starting nodes

        return the minimum

        Considering data structures:
        - BFS - No bc there is weights
        - Dijkstras gives the us the shortest path 

        1) Build adj graph

        k = 1        0   1                  2          3    4
        adj_list = [[] [(1, 2), (4, 4)], [(1, 3)], [(1, 4), []]]
        
        visited = [1, 2, 3, 4]

        [0, 1]
        [0+1, 2]
        [0+1+1, 3]
        [0+1+1+1, 4]

        len(visited) = n return weight = 3

        What I did wrong:
        - Tried sorting before hand while we can let the dijkstras algo handle this
        it because it will handle from this cur_node what is the next cheapest node
        - heappush to maintain the heap invariants

        What i did correct:
        - Keep track of the path with the heap, current_node
        - visited list to let us know we have already found the cheapest way to get to this node so continue
        - if len visited == n: we connected every node
        """

        adj_list = [[] for _ in range(n + 1)]
        for start, nei, weight in times:
            adj_list[start].append((weight, nei)) # we can prioritize the weight over the nei

        # consider where it came from we can't allow a loop
        
        heap = [(0, k)] # start_wt, start_node
        visited = set() # we gotta make sure that we dont

        while heap:
            wt, node = heapq.heappop(heap)
            
            if node in visited: continue
            visited.add(node)

            if len(visited) == n:
                return wt
            
            for _ in range(len(adj_list[node])):
                additional_weight, nei = heapq.heappop(adj_list[node])
                heapq.heappush(heap, (wt + additional_weight, nei))

        return -1
                



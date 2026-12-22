class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        
        """
        u_i, v_i, t_i
        src node, target node time (weight)

        n nodes
        k = the starting position

        1) adj_list
        """
        adj_list = [[] for _ in range(n + 1)]
        
        # set up whenever we are at a node what nei's can we travel to from here
        for src, nei_node, weight in times:
            adj_list[src].append((weight, nei_node))
        
        visited = set() 

        # populate the heap with the starting pos

        heap = [(0, k)] # weight to get to this node, current_node
        while heap:

            # pop the current weight and node
            cur_weight, cur_node = heapq.heappop(heap)
                
            if cur_node in visited: # if we have visited we have already found the path to this node that is the least so we can continue
                continue

            # mark it
            visited.add(cur_node)
            if len(visited) == n: # we have visited every node (meaning we have found the min path if possible to connect all nodes to recieve a signal)
                return cur_weight
                

            # look at the new wt to get to the nei node
            for weight, nei_node in adj_list[cur_node]:
                new_weight, new_node = cur_weight + weight, nei_node
                # heap push that way we can maintain the min heap invariants of having it pop the minimum each time
                heapq.heappush(heap, (new_weight, new_node))
        
        return -1
        

        


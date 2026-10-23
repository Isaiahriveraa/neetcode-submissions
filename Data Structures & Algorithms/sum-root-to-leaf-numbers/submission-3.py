# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: Optional[TreeNode]) -> int:
        
        """
        we want the 

        1 -> 2 -> 9
        1 -> 2 -> 2
        """
        def dfs(root, cur_sum):

            if not root:
                return 0

            cur_sum = (cur_sum * 10) + root.val
            if not root.left and not root.right:
                return cur_sum

            # consider the case so we have to get the res mult by 10 then add the res
            left = dfs(root.left, cur_sum)
            right = dfs(root.right, cur_sum)
            
            return left + right
        
        return dfs(root, 0)
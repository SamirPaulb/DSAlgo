# https://leetcode.com/problems/insert-into-a-binary-search-tree/description/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        def solve(root):
            if not root: 
                return TreeNode(val)
            if root.val < val:
                root.right = solve(root.right)
            else:
                root.left = solve(root.left)
            return root
        return solve(root)


# Time: O(H)
# Space: O(H)

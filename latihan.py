# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def binaryTreePaths(self, root: Optional[TreeNode]) -> List[str]:
        result = []

        def dfs(node, path):
            if not node:
                return

            # Tambahkan node sekarang ke path
            path += str(node.val)

            # Kalau ini daun, simpan path ke result
            if not node.left and not node.right:
                result.append(path)
                return

            # Kalau bukan daun, tambahkan "->" untuk lanjut
            path += "->"
            dfs(node.left, path)
            dfs(node.right, path)

        dfs(root, "")
        return result

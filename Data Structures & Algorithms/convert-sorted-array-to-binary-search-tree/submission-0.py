class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        
        def create_tree(left, right):
            if left > right:
                return None
            mid = (left + right) // 2

            root = TreeNode(nums[mid])
            root.left = create_tree(left, mid - 1)
            root.right = create_tree(mid + 1, right)
            return root
        
        n = len(nums)
        return create_tree(0, n - 1)
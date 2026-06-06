from dsa.tree import TreeNode


class BST:

    def search(self, root: TreeNode, target: int) -> bool:
        if not root:
            return False

        if target > root.value:
            self.search(root.right, target)
        elif target < root.value:
            self.search(root.left, target)
        else:
            return True

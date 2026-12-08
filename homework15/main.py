from typing import Optional


class TreeNode:
    def __init__(
        self,
        val: int,
        left: Optional["TreeNode"] = None,
        right: Optional["TreeNode"] = None,
    ) -> None:
        self.val: int = val
        self.left: Optional["TreeNode"] = left
        self.right: Optional["TreeNode"] = right


def is_valid_bst(root: Optional[TreeNode]) -> bool:

    def validate(
        node: Optional[TreeNode],
        low: float = float("-inf"),
        high: float = float("inf"),
    ) -> bool:
        if node is None:
            return True

        if not (low < node.val < high):
            return False

        return validate(node.left, low, node.val) and validate(
            node.right, node.val, high
        )

    return validate(root)


if __name__ == "__main__":
    tree_valid = TreeNode(10, left=TreeNode(5), right=TreeNode(15))
    print(f"Чи є дерево коректним BST: {is_valid_bst(tree_valid)}")  # True

    tree_invalid = TreeNode(
        10,
        left=TreeNode(5, right=TreeNode(12)),
        right=TreeNode(15),
    )
    print(f"Чи є дерево коректним BST: {is_valid_bst(tree_invalid)}")
class TreeNode:
    def __init__(self, data=None, left = None, right = None):
        self.data = data
        self.left = left
        self.right = right

root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)

class Dfs:
    def preorder(self, root):
        if not root:
            return
        print(root.data, end = " ")
        self.preorder(root.left)
        self.preorder(root.right)

    def inorder(self, root):
        if not root:
            return
        self.inorder(root.left)
        print(root.data, end = " ")
        self.inorder(root.right)

    def postorder(self, root):
        if not root:
            return
        self.postorder(root.left)
        self.postorder(root.right)
        print(root.data, end = " ")

t = Dfs()
print("PreOrder: ")
t.preorder(root)
print("\nInOrder:")
t.inorder(root)
print("\nPostOrder:")
t.postorder(root)

# Inverting Binary Tree
def invert_tree(root):
    if not root:
        return
    root.left, root.right = root.right, root.left
    invert_tree(root.left)
    invert_tree(root.right)
    return root

print("\n---Before Inversion---")
t.inorder(root)

invert_tree(root)

print("\n---After Inversion---")
t.inorder(root)
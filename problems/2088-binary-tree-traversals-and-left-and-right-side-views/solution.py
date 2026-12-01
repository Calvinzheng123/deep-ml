from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def tree_views(values):
    """Return a dict of the six traversals of the tree given in level order."""
    if not values or values[0] is None:
        return {
            "preorder": [],
            "inorder": [],
            "postorder": [],
            "levels": [],
            "left_view": [],
            "right_view": [],
        }
    
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1

    preorder, inorder, postorder = [], [], []
    def dfs(node):
        if not node:
            return 
        preorder.append(node.val)
        dfs(node.left)
        inorder.append(node.val)
        dfs(node.right)
        postorder.append(node.val)
    dfs(root)
    levels = []
    q = deque([root])
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        levels.append(level)

    return {
        "preorder": preorder,
        "inorder": inorder,
        "postorder": postorder,
        "levels": levels,
        "left_view": [lvl[0] for lvl in levels],
        "right_view": [lvl[-1] for lvl in levels],}

    

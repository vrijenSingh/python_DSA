

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None   

def insert(root, data):
    if root is None:
        return Node(data)
    else:
        if data < root.data:
            root.left = insert(root.left, data)
        else:
            root.right = insert(root.right, data)
    return root
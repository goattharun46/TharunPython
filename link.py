class Node:

    def __init__(self, data):

        self.data = data

        self.left = None

        self.right = None
class BST:

    def __init__(self):

        self.root = None
     
    def insert(self, data):

        new_node = Node(data)
         
        if self.root is None:

            self.root = new_node

            return
        cur = self.root

        while True:

            if data < cur.data:

                if cur.left is None:

                    cur.left = new_node

                    return

                cur = cur.left

            elif data > cur.data:

                if cur.right is None:

                    cur.right = new_node

                    return

                cur = cur.right

            else:

                return
     
    def inorder(self, node):

        if node:

            self.inorder(node.left)

            print(node.data, end=" ")

            self.inorder(node.right)
    def search(self, data):

        cur = self.root

        while cur:

            if cur.data == data:

                return cur

            elif data < cur.data:

                cur = cur.left

            else:

                cur = cur.right

        return None
bst = BST()

for v in [5, 3, 7, 1, 4, 6, 8]:

    bst.insert(v)

bst.inorder(bst.root)
node = bst.search(4)

 
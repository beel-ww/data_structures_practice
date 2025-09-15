from collections import deque
from typing import List

class Node:
    def __init__(self, val: int):
        self.val: int = val
        self.left: Node | None = None
        self.right: Node | None = None

class BinSrchTree:
    def __init__(self):
        self.root: Node | None = None

    def add_node(self, val: int):
        if self.root is None:
            self.root = Node(val)
            return

        new_node = Node(val)
        parent: Node = self.root
        
        while True:
            if val < parent.val:
                if parent.left is None:
                    parent.left = Node(val)
                    return
                parent = parent.left
            elif val > parent.val:
                if parent.right is None:
                    parent.right = Node(val)
                    return
                parent = parent.right
            else:
                # no duplicates
                return

    def remove_node(self, val: int) -> bool:
        parent = None
        curr = self.root

        while curr and curr.val != val:
            parent = curr
            if val < curr.val:
                curr = curr.left
            else:
                curr = curr.right

        if not curr:
            return False

        # has two children
        if curr.left and curr.right:
            # get inorder successor (min of right subtree)
            succ_parent = curr
            succ = curr.right
            while succ.left:
                succ_parent = succ
                succ = succ.left

            curr.val = succ.val

            # delete successor
            curr, parent = succ, succ_parent

        # node has 0 or 1 child
        child = curr.left if curr.left else curr.right

        if not parent:
            # Deleting the root
            self.root = child
        elif parent.left == curr:
            parent.left = child
        else:
            parent.right = child

        return True


    def dfs_pre(self) -> List[int]:
        if self.root is None:
            return []
        
        explored: List[Node] = []
        discovered = [self.root]

        while discovered:
            node = discovered.pop()
            explored.append(node)
            if node.right:
                discovered.append(node.right)
            if node.left:
                discovered.append(node.left)

        return [i.val for i in explored]

    def bfs(self) -> List[int]:
        if self.root is None:
            return []

        explored = []
        discovered = []
        discovered = deque([self.root])

        while discovered:
            node = discovered.popleft()
            explored.append(node)

            if node.left:
                discovered.append(node.left)
            if node.right:
                discovered.append(node.right)

        return [i.val for i in explored]
    
bst = BinSrchTree()
bst.add_node(10)
bst.add_node(8)
bst.add_node(7)
bst.add_node(9)
bst.add_node(12)
bst.add_node(11)
bst.add_node(13)
print(bst.dfs_pre())
print(bst.bfs())

bst.remove_node(13)
print(bst.bfs())

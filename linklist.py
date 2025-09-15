class Node:
    def __init__(self, val, point=None):
        self.val = val
        self.next = point

class Linked:
    def __init__(self):
        self.head = None
        self.length = 0

    def insert_front(self, val):
        new_node = Node(val, point=self.head)
        self.head = new_node
        self.length += 1

    def insert_end(self, val):
        new_node = Node(val)

        if self.head is None:
            self.head = new_node
            self.length += 1
            return

        node_itr = self.head
        while node_itr.next:
            node_itr = node_itr.next
        node_itr.next = new_node
        self.length += 1
        return
    
    def insert_idx(self, data, idx):
        if idx == 0:
            self.insert_front(data)
            return
        
        pstn = 0
        node_itr = self.head
        while node_itr is not None and pstn + 1 != idx:
            pstn += 1
            node_itr = node_itr.next

        if node_itr is not None:
            new_node = Node(data, point=node_itr.next)
            node_itr.next = new_node
            self.length += 1
        else:
            print("Index not in range.")

    def remove_front(self):
        if self.head is None:
            return
        self.head = self.head.next
        self.length -= 1

    def remove_end(self):
        current_node = self.head
        
        if current_node is None:
            print("Empty list.")
            return
        
        if current_node.next is None:
            self.head = None
            self.length -= 1
            return

        while current_node.next and current_node.next.next:
            current_node = current_node.next
        current_node.next = None
        self.length -= 1

    def remove_idx(self, idx):
        if self.head is None:
            print("Empty list.")
            return
        
        if idx == 0:
            self.head = self.head.next
            self.length -= 1
            return

        pstn = 0
        curr_node = self.head
        while curr_node is not None and pstn + 1 != idx:
            pstn += 1
            curr_node = curr_node.next

        if curr_node is None or curr_node.next is None:
            print("Out of range.")
            return
        
        curr_node.next = curr_node.next.next
        self.length -= 1


    def __str__(self):
        vals = []

        node = self.head
        while node is not None:
            vals.append(str(node.val))
            node = node.next
        
        valstr = " -> ".join(vals) + f" length: {str(self.length)}"
        return valstr
    
    def __len__(self):
        return self.length
    
a = Linked()
a.insert_front(25)
a.insert_idx(53, 1)
a.insert_end(55)
a.remove_end()
a.remove_front()
a.insert_front(88)
a.insert_front(123)
print(a)
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


class DubbleLinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def append_last(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current is not None:
                current = current.next
            current.next = new_node
            new_node.prev = current
        self.size += 1

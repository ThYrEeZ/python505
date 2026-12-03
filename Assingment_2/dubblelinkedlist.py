class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


class DubbleLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def append_last(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1

    def print_forward(self):
        current = self.head
        while current.next is not None:
            print(current.data, end=" ")
            current = current.next
        print(current.data, end=" ")
        print()

    def print_reversed(self):
        current = self.tail
        while current.prev is not None:
            print(current.data, end=" ")
            current = current.prev
        print(current.data, end=" ")
        print()


class Quue  

dll = DubbleLinkedList()
dll.append_last(1)
dll.append_last(2)
dll.append_last(3)
dll.append_last(4)

dll.print_forward()
dll.print_reversed()

from stack import Stack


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

    def append_first(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        self.size += 1

    def pop_first(self):
        if self.head is None:
            return None
        removed = self.head
        self.head = removed.next
        if self.head is None:
            self.tail = None
        else:
            self.head.prev = None
        self.size -= 1
        return removed.data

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


class Queue:
    def __init__(self):
        self.dll = DubbleLinkedList()
        self.dll

    def enque(self, data):
        return self.dll.append_last(data)

    def deque(self):
        return self.dll.pop_first()

    def is_empty(self):
        return self.dll.size == 0


dll = DubbleLinkedList()


string = "racecar"


def palindrome_stack_queue(str):
    q = Queue()
    s = Stack()
    resultq = ""
    results = ""
    for c in str:
        q.enque(c)
        s.push(c)

    while s.size > 0:
        results += s.pop()
        resultq += q.deque()

    return resultq == results


print(palindrome_stack_queue(string))

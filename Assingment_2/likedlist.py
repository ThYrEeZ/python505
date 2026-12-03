class Nodes:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def append(self, data):
        new_node = Nodes(data)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self.size += 1

    def to_list(self):
        if self.head is None:
            return None
        else:
            result = []
            current = self.head
            while current is not None:
                result.append(current.data)
                current = current.next
            return result

    def print_list(self):
        if self.head is None:
            return None
        else:
            current = self.head
            while current is not None:
                print(current.data, "->", end='')
                current = current.next
            if current is None:
                print(" NONE", end="")
            return

    def __iter__(self):
        return LinkIter(self.head)

    def reverse_list(self):
        if self.head is None:
            return None
        prev = None
        current = self.head
        while current is not None:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev


class LinkIter:
    def __init__(self, head):
        self.next = head

    def __next__(self):
        if self.next is None:
            raise StopIteration
        else:
            val = self.next.data
            self.next = self.next.next
            return val


lst = LinkedList()

lst.append(10)
lst.append(20)
lst.append(30)
lst.to_list()
lst.print_list()
lst.reverse_list()
lst.print_list()

class MinHeap:
    def __init__(self):
        self.heap = []

    def push(self, data):
        self.heap.append(data)
        index = len(self.heap) - 1
        while index > 0:
            parent = (index-1)//2
            if self.heap[index] <= self.heap[parent]:
                self.heap[index], self.heap[parent] == self.heap[parent], self.heap[parent]
            else:
                break
            index = parent

    def pop(self, data):
        for i in self.heap:
            

        self.heap.pop(data)


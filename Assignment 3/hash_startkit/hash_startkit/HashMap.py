import math



# A hash map where each key is a string
class HashMap:

    def __init__(self, init_capacity=8, load_factor=0.75):
        self.delete = object()  # Delete object
        self.size = 0
        self.load_factor = load_factor
        self.capacity = self.next_prime(init_capacity)
        self.table = [None] * self.capacity

    # Return next larger prime number
    def next_prime(self, n):
        if n <= 2:
            return 2
        else:
            while True:
                is_prime = True

                for i in range(2, int(math.sqrt(n)) + 1):
                    if n % i == 0:
                        is_prime = False
                        break
                if is_prime:
                    return n

                n += 1


    # Display table content. Only non-empty slots
    def __str__(self):
        output = "Table content, only non-empty slots\n"
        for i, items in enumerate(self.table):
            if items is not None:
                output += f"{i} \t {items} \n"
        return output

    # Element count
    def get_size(self):
        return self.size

    # Table size
    def get_capacity(self):
        return self.capacity

    # Load factor
    def get_loadfactor(self):
        return self.size / self.capacity

    # Prime number based hash function for strings
    def prime_hash(self, str):
        result = 7

        for char in str:
            result += ord(char) + (result * 31)

        return result

    # Increase table size. The size is always a prime number
    def rehash(self):
        temp = self.table
        buckets = self.next_prime(self.capacity * 2)

        self.table = [None] * buckets
        self.size = 0
        self.capacity = buckets

        for items in temp:
            if items is not None:
                self.put(items[0], items[1])
        temp = None

    # Add key/value pair if key not already added.
    # Updates value if key already added.
    def put(self, key, value):
        hashedkey = self.prime_hash(key)
        bucket = hashedkey % self.capacity

        if self.size >= self.load_factor * self.capacity:
            self.rehash()
            self.put(key, value)
            return


        index = 0
        while index < self.capacity:
            pos = (bucket + index**2) % self.capacity
            index += 1
            if self.table[pos] is None:
                self.table[pos] = (key, value)
                self.size += 1
                return
            elif self.table[pos][0] == key:
                self.table[pos] = (key, value)
                return

    # Returns value for a given key, returns None for missing key.

    def get(self, key):
        hashedkey = self.prime_hash(key)
        bucket = hashedkey % self.capacity

        index = 0
        while index < self.capacity:
            pos = (bucket + index**2) % self.capacity
            index += 1
            if self.table[pos] is None:
                return None
            elif self.table[pos][0] == key:
                return self.table[pos]


    # Remove key/value pair for given key.
    # Returns True if succesful, returns False if key is missing.
    def remove(self, key):
        pass

    # Returns all key/value pairs as a list of tuples.
    # Does not include None and Delete entries
    def as_list(self):
        lst = []
        for i in self.table:
            if i is not None:
                lst.append(i)
        return lst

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
        pass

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
        current = tuple(key, value)
        hashedkey = self.prime_hash(key)


    # Returns value for a given key, returns None for missing key.
    def get(self, key):
        pass

    # Remove key/value pair for given key.
    # Returns True if succesful, returns False if key is missing.
    def remove(self, key):
        pass

    # Returns all key/value pairs as a list of tuples.
    # Does not include None and Delete entries
    def as_list(self):
        pass

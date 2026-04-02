class Array:
    def __init__(self, capacity):
        self.capacity = capacity
        self.arr = [0] * capacity
        self.size = 0
    def insert(self, index,element):
        if self.size >= self.capacity or index < 0 or index > self.size:
            print("Insert failed: Invalid index or array is full")
            return False
        for i in range(self.size, index, -1):
            self.arr[i] = self.arr[i - 1]
        self.arr[index] = element
        self.size += 1
        return True 
    def delete(self, index):
        if index < 0 or index >= self.size:
            print("Delete failed: Invalid index")
            return False
        for i in range(index, self.size - 1):
            self.arr[i] = self.arr[i + 1]
        self.size -= 1
        return True
    def get(self, index):
        if index < 0 or index >= self.size:
            print("Get failed: Invalid index")
            return -1
        return self.arr[index]
    def set(self, index, value):
        if index < 0 or index >= self.size:
            print("Set failed: Invalid index")
            return False
        self.arr[index] = value
        return True
    def search(self, target):
        for i in range(self.size):
            if self.arr[i] == target:
                return i
        return -1
    def display(self):
        print("Array:", end=" ")
        for i in range(self.size):
            print(self.arr[i], end=" ")
        print()
    def get_size(self):
        return self.size
    def get_capacity(self):
        return self.capacity
# Test code
if __name__ == "__main__":
    arr = Array(5)
    arr.insert(0, 10)
    arr.insert(1, 20)
    arr.insert(2, 30)
    arr.display()  # Output: Array: 10 20 30
    print("Size:", arr.get_size())  # Output: Size: 3
    print("Capacity:", arr.get_capacity())  # Output: Capacity: 5
    print("Element at index 1:", arr.get(1))  # Output: Element at index 1: 20
    arr.set(1, 25)
    print("Element at index 1 after set:", arr.get(1))  # Output: Element at index 1 after set: 25
    print("Search for element 30:", arr.search(30))  # Output: Search for element 30: 2
    arr.delete(1)
    arr.display()  # Output: Array: 10 30
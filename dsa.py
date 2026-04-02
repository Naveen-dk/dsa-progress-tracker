
class Array:
  def __init__(self, capacity):
      self.capacity = capacity
      self.arr = [0] * capacity
      self.size = 0

  def insert(self, index, element):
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
  array = Array(10)

  array.insert(0, 10)
  array.insert(1, 20)
  array.insert(2, 30)
  array.insert(1, 15)  # Insert in between

  array.display()  # Expected: 10 15 20 30

  array.set(2, 25)
  print("Element at index 2:", array.get(2))  # Expected: 25

  array.delete(1)
  array.display()  # Expected: 10 25 30

  print("Index of 30:", array.search(30))  # Expected: 2

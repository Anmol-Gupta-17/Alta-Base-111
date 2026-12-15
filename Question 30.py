class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

a, b = Node(int(input())), Node(int(input()))
a.next = b
print(a.value, "->", a.next.value)

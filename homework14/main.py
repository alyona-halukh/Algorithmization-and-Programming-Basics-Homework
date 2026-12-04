from collections import deque


class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def __len__(self):
        return len(self._items)

    def __str__(self):
        return f"Stack({self._items})"


class Queue:
    def __init__(self):
        self._items = deque()

    def enqueue(self, item):
        self._items.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._items.popleft()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty queue")
        return self._items[0]

    def is_empty(self):
        return len(self._items) == 0

    def __len__(self):
        return len(self._items)

    def __str__(self):
        return f"Queue({list(self._items)})"


class Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class SinglyLinkedList:
    def __init__(self, iterable=None):
        self.head = None
        self.tail = None
        self._size = 0

        if iterable is not None:
            for item in iterable:
                self.append(item)

    def append(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self._size += 1
        return True

    def prepend(self, value):
        new_node = Node(value, next_node=self.head)
        self.head = new_node
        if self.tail is None:
            self.tail = new_node
        self._size += 1
        return True

    def pop_first(self):
        if self.head is None:
            raise IndexError("pop_first from empty list")

        removed_node = self.head
        self.head = removed_node.next
        removed_node.next = None
        self._size -= 1

        if self.head is None:
            self.tail = None

        return removed_node.value

    def pop(self):
        if self.head is None:
            raise IndexError("pop from empty list")

        if self.head is self.tail:
            value = self.head.value
            self.head = None
            self.tail = None
            self._size = 0
            return value

        current = self.head
        while current.next is not self.tail:
            current = current.next

        value = self.tail.value
        current.next = None
        self.tail = current
        self._size -= 1
        return value

    def to_list(self):
        result = []
        current = self.head
        while current is not None:
            result.append(current.value)
            current = current.next
        return result

    def __len__(self):
        return self._size

    def __str__(self):
        parts = [str(x) for x in self.to_list()] + ["None"]
        return "Linked List: " + " -> ".join(parts)


# Самоперевірка
if __name__ == "__main__":
    linked_list = SinglyLinkedList()
    linked_list.append(10)
    linked_list.append(20)
    linked_list.pop_first()
    linked_list.prepend(5)
    linked_list.append(30)
    linked_list.pop()
    linked_list.append(40)
    print(linked_list)
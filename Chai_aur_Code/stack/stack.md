class EmptyStackError(Exception):
    """Raised when pop/peek is called on an empty stack."""


class Stack:
    """Array-based stack. Top of the stack = END of the list."""

    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)          # O(1)

    def pop(self):
        if self.is_empty():
            raise EmptyStackError("Stack is empty.")
        return self._items.pop()           # O(1)

    def peek(self):
        if self.is_empty():
            raise EmptyStackError("Stack is empty.")
        return self._items[-1]             # O(1)

    def is_empty(self):
        return len(self._items) == 0

    def __len__(self):
        return len(self._items)

    def __repr__(self):
        return f"Stack(bottom -> top: {self._items})"


class _Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next


class LinkedStack:
    """Linked-list-based stack. Top of the stack = HEAD of the list."""

    def __init__(self):
        self._head = None
        self._size = 0

    def push(self, value):
        self._head = _Node(value, self._head)   # O(1): insert at beginning
        self._size += 1

    def pop(self):
        if self._head is None:
            raise EmptyStackError("Stack is empty.")
        value = self._head.data
        self._head = self._head.next            # O(1): delete at beginning
        self._size -= 1
        return value

    def peek(self):
        if self._head is None:
            raise EmptyStackError("Stack is empty.")
        return self._head.data

    def is_empty(self):
        return self._head is None

    def __len__(self):
        return self._size


def is_balanced(expr):
    """Classic stack application: check (), {}, [] brackets."""
    pairs = {")": "(", "}": "{", "]": "["}
    st = Stack()
    for ch in expr:
        if ch in "({[":
            st.push(ch)
        elif ch in pairs:
            if st.is_empty() or st.pop() != pairs[ch]:
                return False
    return st.is_empty()


if __name__ == "__main__":
    stk = Stack()
    stk.push(10)
    stk.push(20)
    stk.push(30)
    print(stk.peek())   # 30
    print(stk.pop())    # 30
    print(stk.pop())    # 20
    print(stk.pop())    # 10
    print(stk.is_empty())  # True
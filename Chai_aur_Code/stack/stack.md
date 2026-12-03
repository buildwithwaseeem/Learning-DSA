# Stack in Python — Learning Notes

> **Topic:** Stack (array/list based implementation)
> **Language:** Python 3
> **Principle:** **LIFO** — Last In, First Out
> **Previous topics:** SLL, DLL, Circular LL

---

## Table of Contents

1. [What is a Stack?](#1-what-is-a-stack)
2. [Core Operations](#2-core-operations)
3. [My Implementation](#3-my-implementation)
4. [Dry Run](#4-dry-run)
5. [Code Review](#5-code-review)
6. [Improved Implementation (array based)](#6-improved-implementation-array-based)
7. [Stack using a Linked List](#7-stack-using-a-linked-list)
8. [Complexity](#8-complexity)
9. [Applications](#9-applications)
10. [Common Mistakes](#10-common-mistakes)
11. [Practice Problems](#11-practice-problems)

---

## 1. What is a Stack?

A stack is a linear data structure where insertion and deletion happen at **only one end**, called the **top**. The element added last is removed first (**LIFO**).

Real-life examples: a pile of plates, the Undo button, the browser Back button.

```
        push(30) ──▶ ┌────┐ ◀── pop() / peek()
                     │ 30 │  ← top
                     ├────┤
                     │ 20 │
                     ├────┤
                     │ 10 │  ← bottom
                     └────┘
```

---

## 2. Core Operations

| Operation | Meaning |
|---|---|
| `push(x)` | Add `x` on the top |
| `pop()` | Remove and return the top element |
| `peek()` | Return the top element **without removing it** |
| `is_empty()` | Is the stack empty? |
| `length` / `len()` | Number of elements |

Two error situations:
- **Underflow:** `pop()` or `peek()` on an empty stack
- **Overflow:** pushing into a full fixed-size stack (a Python list grows dynamically, so it doesn't happen here)

---

## 3. My Implementation

```python
class stack:
    def __init__(self):
        self.s = []

    def length(self):
        return len(self.s)

    def push(self, value):
        self.s.insert(0, value)

    # to check the top element
    def peek(self):
        if len(self.s) == 0:
            raise Exception("Stack is empty.")
        else:
            return self.s[0]

    def pop(self):
        if len(self.s) == 0:
            raise Exception("Stack is empty.")
        else:
            return self.s.pop(0)

stk = stack()
stk.push(10)
stk.push(20)
stk.push(30)
print(stk.peek())
print(stk.pop())
print(stk.pop())
print(stk.pop())
```

**Design choice:** the top of the stack is **index 0** of the list.

---

## 4. Dry Run

| Step | Call | `self.s` (index 0 on the left = top) | Output |
|---|---|---|---|
| 1 | `push(10)` | `[10]` | |
| 2 | `push(20)` | `[20, 10]` | |
| 3 | `push(30)` | `[30, 20, 10]` | |
| 4 | `peek()` | `[30, 20, 10]` | `30` |
| 5 | `pop()` | `[20, 10]` | `30` |
| 6 | `pop()` | `[10]` | `20` |
| 7 | `pop()` | `[]` | `10` |

**Output:** `30`, `30`, `20`, `10`. LIFO is working correctly.

---

## 5. Code Review

### What was done well ✅
- Correct LIFO behaviour; the driver output is right.
- Empty-stack check in both `peek` and `pop` (underflow handled).
- `peek` does not remove the element, `pop` does.
- Clean separation: the list is hidden inside the class.

### Improvement 1 — Performance: `insert(0, x)` and `pop(0)` are O(n) 🟠

A Python list is an array. Inserting or removing at **index 0** shifts every other element. So `push` and `pop` cost **O(n)**, but a stack operation should be **O(1)**.

I measured it on the original code:

| Number of pushes | Time (original) | Time using `append`|
|---|---|---|
| 20,000 | 0.055 s | 0.0006 s |
| 80,000 | 0.692 s | 0.0027 s |

Pushes became 4× more but time became ~12× more — that is the quadratic growth of O(n) per push. `append()` and `pop()` at the **end** of a list are O(1).

**Fix:** make the **end** of the list the top.

### Improvement 2 — Raise a specific exception 🟡

`raise Exception(...)` is too generic; a caller cannot catch only "stack empty". Use a custom exception (or Python's `IndexError`).

### Improvement 3 — Style 🟡

- Class names use CapWords: `Stack`, not `stack` (PEP 8). A lowercase name can also shadow other things by mistake.
- Add `is_empty()`, and `__len__` so `len(stk)` works.
- `self.s` → `self._items` (underscore = internal use).
- `if ...: raise` doesn't need `else` after it.

---

## 6. Improved Implementation (array based)

```python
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


if __name__ == "__main__":
    stk = Stack()
    stk.push(10)
    stk.push(20)
    stk.push(30)
    print(stk.peek())      # 30
    print(stk.pop())       # 30
    print(stk.pop())       # 20
    print(stk.pop())       # 10
    print(stk.is_empty())  # True
```

The output of the driver is the same as before. Only the internal layout changed: bottom is index 0, top is the last index.

```
self._items = [10, 20, 30]
               ↑          ↑
            bottom       top
```

---

## 7. Stack using a Linked List

Since we just learned linked lists, this is the natural connection: **a stack is a linked list where we only insert and delete at the head.**

- `push` = insert at beginning (O(1), from the SLL lesson)
- `pop` = delete the first node (O(1))
- `peek` = read `head.data`

```python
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
        self._head = _Node(value, self._head)   # insert at beginning
        self._size += 1

    def pop(self):
        if self._head is None:
            raise EmptyStackError("Stack is empty.")
        value = self._head.data
        self._head = self._head.next            # delete first node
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
```

```
push 10, 20, 30:

head → [30] → [20] → [10] → None
        top
```

| | Array (list) stack | Linked-list stack |
|---|---|---|
| push / pop | O(1) amortized | O(1) |
| Memory | Compact | Extra pointer per node |
| Cache friendly | Yes | No |
| Resizing | Occasionally (hidden by Python) | Never |

In Python the list-based stack is the practical choice. The linked version is for understanding.

---

## 8. Complexity

| Operation | Original (`insert(0)`) | Improved (`append`) | Linked stack |
|---|---|---|---|
| `push` | O(n) | **O(1)** amortized | **O(1)** |
| `pop` | O(n) | **O(1)** | **O(1)** |
| `peek` | O(1) | **O(1)** | **O(1)** |
| `is_empty` / `len` | O(1) | O(1) | O(1) |
| Space | O(n) | O(n) | O(n) |

---

## 9. Applications

| Use | How the stack helps |
|---|---|
| **Undo / Redo** | Last action is undone first |
| **Browser back button** | Last visited page comes back first |
| **Function call stack** | Last called function returns first (recursion) |
| **Balanced brackets** | Last opened bracket must be closed first |
| **Expression evaluation** | Infix → postfix, evaluating postfix |
| **DFS (Depth First Search)** | Explicit stack instead of recursion |
| **Reverse a string/list** | Push all, then pop all |

### Example: balanced brackets (tested)

```python
def is_balanced(expr):
    pairs = {")": "(", "}": "{", "]": "["}
    st = Stack()
    for ch in expr:
        if ch in "({[":
            st.push(ch)
        elif ch in pairs:
            if st.is_empty() or st.pop() != pairs[ch]:
                return False
    return st.is_empty()
```

| Input | Result |
|---|---|
| `"({[]})"` | `True` |
| `"(]"` | `False` (wrong type closes) |
| `"(("` | `False` (never closed → stack not empty) |
| `""` | `True` |
| `"a(b)c]"` | `False` (closing with nothing open) |

---

## 10. Common Mistakes

1. **Using `insert(0, x)` / `pop(0)` on a list** → O(n) per operation. Use the end of the list.
2. **Popping or peeking an empty stack** without checking → always guard (underflow).
3. **Confusing `peek` and `pop`:** `peek` only looks, `pop` removes.
4. **Forgetting the final `is_empty()` check** in bracket matching (`"(("` leaves the stack non-empty).
5. **Popping before checking empty** in `is_balanced` — the `st.is_empty() or st.pop()` order matters.
6. **Using a stack where order is FIFO** — that needs a **Queue** (next topic).

---

## 11. Practice Problems

**Basic**
- Reverse a string using a stack
- Print the stack elements without destroying the stack
- Check whether a stack is a palindrome
- Add `is_full()` for a fixed-capacity stack

**Intermediate**
- Balanced brackets (done above) — extend it to handle `<>`
- Evaluate a postfix expression (`"2 3 + 4 *"`)
- Convert infix to postfix
- Next Greater Element
- Sort a stack using one extra stack

**LeetCode**
- 20 — Valid Parentheses
- 155 — Min Stack
- 232 — Implement Queue using Stacks
- 739 — Daily Temperatures
- 150 — Evaluate Reverse Polish Notation

---

## Quick Summary

- Stack = **LIFO**, one open end (top). Operations: `push`, `pop`, `peek`.
- The order of the list matters for speed: make the **end** of a Python list the top, so every operation is O(1).
- A stack is also just a linked list with insert/delete at the head only.
- Always handle **underflow** (empty stack).
- Next topic: **Queue** (FIFO).
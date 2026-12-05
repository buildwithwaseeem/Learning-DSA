# Queue in Python — Learning Notes

> **Topic:** Queue (list based implementation)
> **Language:** Python 3
> **Principle:** **FIFO** — First In, First Out
> **Previous topics:** SLL, DLL, Circular LL, Stack

---

## Table of Contents

1. [What is a Queue?](#1-what-is-a-queue)
2. [Stack vs Queue](#2-stack-vs-queue)
3. [Core Operations](#3-core-operations)
4. [My Implementation](#4-my-implementation)
5. [Dry Run](#5-dry-run)
6. [Code Review](#6-code-review)
7. [Improved Implementation (deque)](#7-improved-implementation-deque)
8. [Queue using a Linked List](#8-queue-using-a-linked-list)
9. [Complexity](#9-complexity)
10. [Types of Queues](#10-types-of-queues)
11. [Applications](#11-applications)
12. [Common Mistakes](#12-common-mistakes)
13. [Practice Problems](#13-practice-problems)

---

## 1. What is a Queue?

A queue is a linear data structure where elements are **added at one end (rear)** and **removed from the other end (front)**. The element that came first leaves first (**FIFO**).

Real-life examples: a ticket line, a printer queue, customers at a counter.

```
 enqueue(x)                                    dequeue()
     │                                             │
     ▼                                             ▼
   REAR  ◀── [ 30 ] ◀── [ 20 ] ◀── [ 10 ] ◀──  FRONT
```

---

## 2. Stack vs Queue

| | Stack | Queue |
|---|---|---|
| Rule | LIFO | **FIFO** |
| Insert at | Top | Rear |
| Remove from | Top | Front |
| Ends used | One | **Two** |
| Example | Undo, call stack | Ticket line, print jobs |

Because a queue works at **two ends**, the data structure behind it matters more than for a stack (see the performance issue below).

---

## 3. Core Operations

| Operation | Other names | Meaning |
|---|---|---|
| `enqueue(x)` | insert, add, offer | Add `x` at the rear |
| `dequeue()` | delete, remove, poll | Remove and return the front element |
| `front()` | peek | Look at the front without removing |
| `is_empty()` | | Is the queue empty? |
| `len()` | size | Number of elements |

---

## 4. My Implementation

```python
class Queue:
    def __init__(self):
        self.items = []

    def isEmpty(self):
        return len(self.items) == 0

    def insert(self, value):
        self.items.append(value)

    def delete(self):
        if self.isEmpty():
            print("Queue is Empty.")
        else:
            return self.items.pop(0)


q = Queue()
q.insert(10)
q.insert(20)
q.insert(30)

print(q.delete())
print(q.delete())
print(q.delete())
q.delete()
```

**Design:** rear = end of the list, front = index 0.

---

## 5. Dry Run

| Step | Call | `self.items` (front on the left) | Output |
|---|---|---|---|
| 1 | `insert(10)` | `[10]` | |
| 2 | `insert(20)` | `[10, 20]` | |
| 3 | `insert(30)` | `[10, 20, 30]` | |
| 4 | `delete()` | `[20, 30]` | `10` |
| 5 | `delete()` | `[30]` | `20` |
| 6 | `delete()` | `[]` | `30` |
| 7 | `delete()` | `[]` | `Queue is Empty.` |

**Output:**
```
10
20
30
Queue is Empty.
```

FIFO is working correctly: 10 went in first and came out first.

---

## 6. Code Review

### What was done well ✅
- Correct FIFO behaviour.
- `isEmpty()` helper is reused instead of repeating `len(...) == 0`.
- Empty-queue check exists before removing (underflow handled).
- `insert` uses `append`, which is O(1).

### Improvement 1 — `pop(0)` is O(n) 🟠

The same issue as in the Stack lesson. Removing from **index 0** of a Python list shifts all remaining elements, so each `delete()` costs **O(n)**. A queue operation should be **O(1)**.

Measured on the original code:

| Elements | `list.pop(0)` (original) | `deque.popleft()` |
|---|---|---|
| 20,000 | 0.0289 s | 0.0004 s |
| 80,000 | 0.4774 s | 0.0019 s |

4× more elements → ~16× more time for the list. That is quadratic growth.

**Fix:** use `collections.deque`, which is built for fast operations at **both** ends. (Note: for the Stack the fix was "use the other end of the list". Here both ends are needed, so the list can't solve it; a `deque` can.)

### Improvement 2 — `delete()` prints and returns `None` on empty 🟠

```python
r = q.delete()     # queue empty
print(r)           # None   (the caller can't tell "empty" from a stored None)
```

The method prints a message and silently returns `None`. A caller cannot react to it, and if the queue actually contains `None` as a value, the two cases look the same. **Raise an exception** instead (same approach as the Stack).

### Improvement 3 — Missing operations and naming 🟡

- No `front()`/`peek()` and no `__len__`.
- Standard names are `enqueue` / `dequeue` (`insert`/`delete` also mean other things in lists and linked lists).
- PEP 8: `isEmpty` → `is_empty`; `self.items` → `self._items`.

---

## 7. Improved Implementation (deque)

```python
from collections import deque


class EmptyQueueError(Exception):
    """Raised when dequeue/front is called on an empty queue."""


class Queue:
    """Queue using deque. FIFO: add at rear, remove from front."""

    def __init__(self):
        self._items = deque()

    def enqueue(self, value):
        self._items.append(value)            # O(1)

    def dequeue(self):
        if self.is_empty():
            raise EmptyQueueError("Queue is empty.")
        return self._items.popleft()         # O(1)

    def front(self):
        if self.is_empty():
            raise EmptyQueueError("Queue is empty.")
        return self._items[0]

    def is_empty(self):
        return len(self._items) == 0

    def __len__(self):
        return len(self._items)

    def __repr__(self):
        return f"Queue(front -> rear: {list(self._items)})"


if __name__ == "__main__":
    q = Queue()
    q.enqueue(10)
    q.enqueue(20)
    q.enqueue(30)
    print(q.dequeue())   # 10
    print(q.dequeue())   # 20
    print(q.dequeue())   # 30
    try:
        q.dequeue()
    except EmptyQueueError as e:
        print(e)         # Queue is empty.
```

---

## 8. Queue using a Linked List

A queue is a linked list where **insertion happens at the tail** and **deletion at the head**. We need both a `head` and a `tail` pointer.

(If we only had `head`, `enqueue` would have to walk the whole list: O(n), exactly the `insertAtEnd` cost from the SLL lesson. The `tail` pointer makes it O(1).)

```python
class _Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedQueue:
    """front = head (delete here), rear = tail (insert here)."""

    def __init__(self):
        self._head = None
        self._tail = None
        self._size = 0

    def enqueue(self, value):
        new = _Node(value)
        if self._tail is None:             # empty queue
            self._head = self._tail = new
        else:
            self._tail.next = new
            self._tail = new
        self._size += 1

    def dequeue(self):
        if self._head is None:
            raise EmptyQueueError("Queue is empty.")
        value = self._head.data
        self._head = self._head.next
        if self._head is None:             # queue became empty
            self._tail = None
        self._size -= 1
        return value

    def front(self):
        if self._head is None:
            raise EmptyQueueError("Queue is empty.")
        return self._head.data

    def is_empty(self):
        return self._head is None

    def __len__(self):
        return self._size
```

```
head → [10] → [20] → [30] → None
 front                 ↑
                      tail (rear)
```

**Edge case to remember:** when the last element is dequeued, `head` becomes `None` — and `tail` must be set to `None` too. Otherwise `tail` points to a deleted node and the next `enqueue` attaches to garbage.

Tested: enqueue 10, 20, 30 → dequeue ×3 gives 10, 20, 30, `tail` is `None` afterwards, a new `enqueue(5)` works, and dequeue on empty raises the error.

---

## 9. Complexity

| Operation | Original (`list.pop(0)`) | `deque` | Linked queue (with tail) |
|---|---|---|---|
| `enqueue` | O(1) amortized | **O(1)** | **O(1)** |
| `dequeue` | **O(n)** | **O(1)** | **O(1)** |
| `front` | O(1) | O(1) | O(1) |
| `is_empty` / `len` | O(1) | O(1) | O(1) |
| Space | O(n) | O(n) | O(n) + pointers |

---

## 10. Types of Queues

| Type | Idea |
|---|---|
| **Simple queue** | What we built: FIFO |
| **Circular queue** | The rear wraps around to reuse freed space in a fixed-size array (like the circular linked list idea) |
| **Double-ended queue (deque)** | Insert and delete at **both** ends |
| **Priority queue** | The element with the highest priority leaves first, not the oldest (`heapq`) |

---

## 11. Applications

- **CPU / task scheduling** (round-robin)
- **Printer and request queues**
- **BFS (Breadth First Search)** in graphs and trees
- **Message queues** (background jobs, e.g. a streaming service processing uploads in order)
- **Buffers** (keyboard input, data streams)

### Example: BFS (tested)

```python
def bfs(graph, start):
    visited, order = {start}, []
    q = Queue()
    q.enqueue(start)
    while not q.is_empty():
        node = q.dequeue()
        order.append(node)
        for nb in graph[node]:
            if nb not in visited:
                visited.add(nb)
                q.enqueue(nb)
    return order

graph = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
print(bfs(graph, "A"))     # ['A', 'B', 'C', 'D']
```

The queue makes BFS visit nodes **level by level** (A, then B and C, then D). With a stack instead of a queue, you get DFS.

---

## 12. Common Mistakes

1. **Using `list.pop(0)`** → O(n) per dequeue. Use `deque.popleft()`.
2. **Printing instead of raising** on empty: the caller gets `None` and cannot handle it.
3. **Linked queue: forgetting `tail = None`** when the queue becomes empty.
4. **Linked queue: forgetting to set `head`** when the first element is enqueued into an empty queue.
5. **Mixing up FIFO and LIFO:** queue → `popleft`, stack → `pop`.
6. **Dequeue on an empty queue without a check** (underflow).

---

## 13. Practice Problems

**Basic**
- Add `front()` and `size()` to your queue
- Print the queue without destroying it
- Reverse a queue (hint: use a stack)
- Generate binary numbers from 1 to n using a queue

**Intermediate**
- Implement a **Circular Queue** with a fixed-size array
- Implement a queue using **two stacks** (LeetCode 232)
- Implement a stack using **two queues** (LeetCode 225)
- Implement a **Priority Queue** using a list, then with `heapq`
- Level-order traversal of a binary tree (BFS)

**LeetCode**
- 232 — Implement Queue using Stacks
- 225 — Implement Stack using Queues
- 622 — Design Circular Queue
- 933 — Number of Recent Calls
- 102 — Binary Tree Level Order Traversal

---

## Quick Summary

- Queue = **FIFO**: `enqueue` at the rear, `dequeue` at the front.
- With a Python list, `pop(0)` is O(n). Use `collections.deque` (O(1) at both ends) or a linked list with `head` + `tail`.
- Raise an exception on underflow instead of printing a message.
- A queue drives **BFS**, scheduling and buffering; a stack drives DFS and undo.
- Next topic: possibly **Circular Queue / Deque / Priority Queue**, or **Trees**.
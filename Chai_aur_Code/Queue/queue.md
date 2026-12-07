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


# -------------------------------------------------------------------------
# Deque (Double-Ended Queue) in Python — Learning Notes

> **Topic:** Deque (list based implementation)
> **Language:** Python 3
> **Idea:** Insert and delete at **both ends**
> **Previous topics:** SLL, DLL, Circular LL, Stack, Queue

---

## Table of Contents

1. [What is a Deque?](#1-what-is-a-deque)
2. [Stack vs Queue vs Deque](#2-stack-vs-queue-vs-deque)
3. [Core Operations](#3-core-operations)
4. [My Implementation](#4-my-implementation)
5. [Dry Run](#5-dry-run)
6. [Code Review](#6-code-review)
7. [Improved Implementation](#7-improved-implementation)
8. [Deque using a Linked List](#8-deque-using-a-linked-list)
9. [Complexity](#9-complexity)
10. [Types of Deque](#10-types-of-deque)
11. [Applications](#11-applications)
12. [Common Mistakes](#12-common-mistakes)
13. [Practice Problems](#13-practice-problems)

---

## 1. What is a Deque?

A **deque** (pronounced "deck") is a linear data structure that allows insertion and deletion at **both the front and the rear**.

```
              insert_at_front ──▶ ┌────┬────┬────┬────┬────┐ ◀── insert_at_rear
                                  │ 50 │ 20 │ 10 │ 30 │ 40 │
              delete_at_front ◀── └────┴────┴────┴────┴────┘ ──▶ delete_at_rear
                                   front                 rear
```

A deque is a **generalization**: if you only use one end, it is a stack; if you insert at the rear and delete at the front, it is a queue.

---

## 2. Stack vs Queue vs Deque

| | Stack | Queue | Deque |
|---|---|---|---|
| Insert at | Top | Rear | **Front and rear** |
| Delete from | Top | Front | **Front and rear** |
| Order | LIFO | FIFO | Both (your choice) |
| Can act as a stack? | — | No | **Yes** |
| Can act as a queue? | No | — | **Yes** |

---

## 3. Core Operations

| Operation | Meaning |
|---|---|
| `insert_at_front(x)` | Add at the front |
| `insert_at_rear(x)` | Add at the rear |
| `delete_at_front()` | Remove and return the front element |
| `delete_at_rear()` | Remove and return the rear element |
| `front()` / `rear()` | Look at either end without removing |
| `is_empty()`, `len()` | Check emptiness / size |

---

## 4. My Implementation

```python
class Deque:
    def __init__(self):
        self.items = []

    def isEmpty(self):
        return len(self.items) == 0

    def insertAtEnd(self, value):
        self.items.append(value)

    def deleteAtFront(self):
        if self.isEmpty():
            print("Queue is Empty.")
        else:
            return self.items.pop(0)

    def insertAtBeg(self, value):
        self.items.insert(0, value)

    def deleteAtEnd(self):
        if self.isEmpty():
            print("Queue is Empty.")
        else:
            return self.items.pop()


dq = Deque()
dq.insertAtEnd(10)
dq.insertAtBeg(20)
dq.insertAtEnd(30)
dq.insertAtEnd(40)
dq.insertAtBeg(50)

print(dq.deleteAtEnd())
print(dq.deleteAtEnd())
print(dq.deleteAtFront())
print(dq.deleteAtFront())
print(dq.deleteAtEnd())
dq.deleteAtEnd()
dq.deleteAtFront()
```

**Design:** front = index 0, rear = last index.

---

## 5. Dry Run

| Step | Call | `self.items` (front on the left) | Output |
|---|---|---|---|
| 1 | `insertAtEnd(10)` | `[10]` | |
| 2 | `insertAtBeg(20)` | `[20, 10]` | |
| 3 | `insertAtEnd(30)` | `[20, 10, 30]` | |
| 4 | `insertAtEnd(40)` | `[20, 10, 30, 40]` | |
| 5 | `insertAtBeg(50)` | `[50, 20, 10, 30, 40]` | |
| 6 | `deleteAtEnd()` | `[50, 20, 10, 30]` | `40` |
| 7 | `deleteAtEnd()` | `[50, 20, 10]` | `30` |
| 8 | `deleteAtFront()` | `[20, 10]` | `50` |
| 9 | `deleteAtFront()` | `[10]` | `20` |
| 10 | `deleteAtEnd()` | `[]` | `10` |
| 11 | `deleteAtEnd()` | `[]` | `Queue is Empty.` |
| 12 | `deleteAtFront()` | `[]` | `Queue is Empty.` |

**Output:**
```
40
30
50
20
10
Queue is Empty.
Queue is Empty.
```

The driver tests all four operations from both ends and also the underflow case on both delete methods. Good test design.

---

## 6. Code Review

### What was done well ✅
- All four deque operations work correctly; the output is right.
- The empty check exists in **both** delete methods.
- Good driver: inserts at both ends, deletes at both ends, then deletes from empty.

### Improvement 1 — Front operations are O(n) 🟠

`insert(0, x)` and `pop(0)` shift every element of the list. Two of your four operations are O(n), and the whole point of a deque is O(1) at **both** ends.

Measured on the original code:

| Elements | `list.insert(0, x)` (original) | `deque.appendleft(x)` |
|---|---|---|
| 20,000 | 0.041 s | 0.001 s |
| 80,000 | 0.605 s | 0.0027 s |

Same quadratic growth as the Queue lesson. (`append()` and `pop()` at the **end** are already O(1) in your code.)

**Fix:** `collections.deque` — `appendleft`, `append`, `popleft`, `pop`, all O(1).

### Improvement 2 — Wrong message 🟡

`"Queue is Empty."` is printed in a class named `Deque` (copy-paste from the Queue lesson). It should say `"Deque is empty."`.

### Improvement 3 — Print and return `None` on empty 🟠

Same issue as the Queue: the caller can't tell "empty" from a stored `None`. Raise an exception instead.

### Improvement 4 — Naming and missing methods 🟡

- `insertAtBeg` / `deleteAtFront` / `insertAtEnd` / `deleteAtEnd` mix "Beg", "Front" and "End". Use a consistent pair: **front / rear**.
- PEP 8: `isEmpty` → `is_empty`, `insertAtBeg` → `insert_at_front`.
- Add `front()`, `rear()`, `__len__`.

---

## 7. Improved Implementation

```python
from collections import deque


class EmptyDequeError(Exception):
    """Raised when a delete/peek is attempted on an empty deque."""


class Deque:
    """Double-ended queue: insert/delete at BOTH ends in O(1)."""

    def __init__(self):
        self._items = deque()

    # ---------- insertion ----------
    def insert_at_front(self, value):
        self._items.appendleft(value)        # O(1)

    def insert_at_rear(self, value):
        self._items.append(value)            # O(1)

    # ---------- deletion ----------
    def delete_at_front(self):
        if self.is_empty():
            raise EmptyDequeError("Deque is empty.")
        return self._items.popleft()         # O(1)

    def delete_at_rear(self):
        if self.is_empty():
            raise EmptyDequeError("Deque is empty.")
        return self._items.pop()             # O(1)

    # ---------- peek ----------
    def front(self):
        if self.is_empty():
            raise EmptyDequeError("Deque is empty.")
        return self._items[0]

    def rear(self):
        if self.is_empty():
            raise EmptyDequeError("Deque is empty.")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def __len__(self):
        return len(self._items)

    def __repr__(self):
        return f"Deque(front -> rear: {list(self._items)})"
```

Running your same driver with the new names gives the same output: `40, 30, 50, 20, 10, Deque is empty.`

> **Note:** Python already has `collections.deque`. We use it *inside* our class for speed. In real projects you would use `collections.deque` directly; building our own class is for learning.

---

## 8. Deque using a Linked List

This is where the **Doubly Linked List** lesson pays off.

With a **singly** linked list, `delete_at_rear` is O(n): to remove the last node you need the node *before* it, and SLL has no `prev` link, so you must walk the whole list.

With a **doubly** linked list and both `head` and `tail` pointers, all four operations are **O(1)**: `tail.prev` gives the previous node instantly.

```python
class _DNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class LinkedDeque:
    """Deque on a doubly linked list with head AND tail pointers."""

    def __init__(self):
        self._head = None
        self._tail = None
        self._size = 0

    def insert_at_front(self, value):
        new = _DNode(value)
        if self._head is None:
            self._head = self._tail = new
        else:
            new.next = self._head
            self._head.prev = new
            self._head = new
        self._size += 1

    def insert_at_rear(self, value):
        new = _DNode(value)
        if self._tail is None:
            self._head = self._tail = new
        else:
            new.prev = self._tail
            self._tail.next = new
            self._tail = new
        self._size += 1

    def delete_at_front(self):
        if self._head is None:
            raise EmptyDequeError("Deque is empty.")
        value = self._head.data
        self._head = self._head.next
        if self._head is None:             # became empty
            self._tail = None
        else:
            self._head.prev = None
        self._size -= 1
        return value

    def delete_at_rear(self):
        if self._tail is None:
            raise EmptyDequeError("Deque is empty.")
        value = self._tail.data
        self._tail = self._tail.prev
        if self._tail is None:             # became empty
            self._head = None
        else:
            self._tail.next = None
        self._size -= 1
        return value
```

```
head → [50] ⇄ [20] ⇄ [10] ⇄ [30] ⇄ [40] ← tail
```

**Edge cases (all tested):**
- Insert into an empty deque → both `head` and `tail` point to the new node.
- Delete the last remaining element → **both** `head` and `tail` must become `None`.
- Delete from empty → raises the error on both ends.
- Insert again after becoming empty → works.

The full class (with `front()`, `rear()`, `is_empty()`, `__len__`) is in `deque_ds.py`.

---

## 9. Complexity

| Operation | Original (list) | `collections.deque` | Doubly linked + tail |
|---|---|---|---|
| Insert at rear | O(1) | **O(1)** | **O(1)** |
| Delete at rear | O(1) | **O(1)** | **O(1)** |
| Insert at front | **O(n)** | **O(1)** | **O(1)** |
| Delete at front | **O(n)** | **O(1)** | **O(1)** |
| `front()` / `rear()` | O(1) | O(1) | O(1) |
| Access by index | O(1) | O(n) in the middle | O(n) |
| Space | O(n) | O(n) | O(n) + 2 pointers per node |

---

## 10. Types of Deque

| Type | Rule |
|---|---|
| **Input-restricted** | Insert at **one** end only, delete at both |
| **Output-restricted** | Delete at **one** end only, insert at both |
| **Full (general) deque** | Both operations at both ends (what we built) |

---

## 11. Applications

| Use | How a deque helps |
|---|---|
| **Palindrome check** | Compare characters from both ends |
| **Sliding window maximum** | Keep useful candidates at both ends (O(n)) |
| **Undo / Redo** | Remove old history from the front, recent from the rear |
| **Browser history** | Move both ways; drop the oldest entries |
| **Work stealing in schedulers** | A worker takes from one end, others steal from the other |
| **Stack or queue in one structure** | One class does both jobs |

### Example 1: palindrome (tested)

```python
def is_palindrome(text):
    dq = Deque()
    for ch in text.lower():
        if ch.isalnum():
            dq.insert_at_rear(ch)
    while len(dq) > 1:
        if dq.delete_at_front() != dq.delete_at_rear():
            return False
    return True
```

| Input | Result |
|---|---|
| `"A man, a plan, a canal: Panama"` | `True` |
| `"abba"` | `True` |
| `"abca"` | `False` |
| `"hello"` | `False` |
| `""` and `"a"` | `True` |

### Example 2: sliding window maximum (tested)

Find the maximum of every window of size `k` in O(n) (LeetCode 239).

```python
from collections import deque

def sliding_window_max(nums, k):
    dq, result = deque(), []          # dq stores INDICES, values decreasing
    for i, x in enumerate(nums):
        while dq and nums[dq[-1]] <= x:   # smaller values can never be a max
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:                # front index left the window
            dq.popleft()
        if i >= k - 1:
            result.append(nums[dq[0]])
    return result

print(sliding_window_max([1, 3, -1, -3, 5, 3, 6, 7], 3))
# [3, 3, 5, 5, 6, 7]
```

Both ends are used: the **rear** removes weaker candidates, the **front** removes elements that left the window.

---

## 12. Common Mistakes

1. **`insert(0, x)` / `pop(0)` on a list** → O(n). Use `collections.deque`.
2. **Singly linked list for a deque** → `delete_at_rear` becomes O(n). Use a doubly linked list.
3. **Forgetting `tail = None`** (or `head = None`) when the last element is deleted.
4. **Forgetting to update `prev`** of the new head / `next` of the new tail in the linked version.
5. **Printing a message instead of raising** on empty.
6. **Copy-paste text:** a "Queue is Empty." message inside the `Deque` class.

---

## 13. Practice Problems

**Basic**
- Add `front()`, `rear()` and `size()`
- Use your deque as a **stack** (only the rear end), then as a **queue**
- Reverse a deque
- Print the deque from rear to front

**Intermediate**
- Rotate a deque left/right by `k` positions
- Implement an **input-restricted** and an **output-restricted** deque
- Implement a **circular deque** with a fixed-size array (LeetCode 641)
- Build a sliding window **minimum**
- Implement an **LRU-style** history list

**LeetCode**
- 641 — Design Circular Deque
- 239 — Sliding Window Maximum
- 1438 — Longest Continuous Subarray With Absolute Diff ≤ Limit
- 862 — Shortest Subarray with Sum at Least K
- 346 — Moving Average from Data Stream

---

## Quick Summary

- A **deque** inserts and deletes at **both ends**; it can behave as a stack, a queue, or both.
- On a Python list, front operations cost O(n); `collections.deque` makes all four O(1).
- On linked lists you need a **doubly** linked list with `head` + `tail` for O(1) at both ends.
- Raise an exception on underflow, keep the naming consistent (front/rear), and fix `head`/`tail` when the deque becomes empty.
- Next topic: **Circular Queue / Priority Queue**, or **Trees**.


# -------------------------------------------------------------------------
# Circular Queue in Python — Learning Notes

> **Topic:** Circular Queue (fixed-size array implementation)
> **Language:** Python 3
> **Principle:** FIFO, with the array treated as a **circle**
> **Previous topics:** SLL, DLL, Circular LL, Stack, Queue, Deque

---

## Table of Contents

1. [Why do we need a Circular Queue?](#1-why-do-we-need-a-circular-queue)
2. [The Idea: Modulo Wrap-Around](#2-the-idea-modulo-wrap-around)
3. [Empty and Full Conditions](#3-empty-and-full-conditions)
4. [My Implementation](#4-my-implementation)
5. [Dry Run](#5-dry-run)
6. [Code Review](#6-code-review)
7. [Improved Implementation](#7-improved-implementation)
8. [Alternative: Using a `count`](#8-alternative-using-a-count)
9. [Complexity](#9-complexity)
10. [Applications](#10-applications)
11. [Common Mistakes](#11-common-mistakes)
12. [Practice Problems](#12-practice-problems)

---

## 1. Why do we need a Circular Queue?

In a **fixed-size** array queue, `front` moves forward as elements are removed. The freed slots at the beginning are never used again, even though the queue says "full".

```
Linear queue, size 5:

after 5 enqueues:   [10][20][30][40][50]    front=0  rear=4
after 2 dequeues:   [ _ ][ _ ][30][40][50]  front=2  rear=4
enqueue(60) → "FULL"!  (even though 2 slots are free)
```

A **circular queue** fixes this: after the last index, `rear` wraps around to index 0 and reuses the free space.

```
after 2 dequeues and enqueue(60), enqueue(70):

[60][70][30][40][50]     front=2   rear=1
  ↑   ↑   ↑
  └───┘   front
  rear wrapped around
```

---

## 2. The Idea: Modulo Wrap-Around

```python
next_index = (index + 1) % size
```

| index | `(index + 1) % 5` |
|---|---|
| 0 | 1 |
| 3 | 4 |
| 4 | **0** ← wraps around |

```
        index 0
     ┌───────────┐
 4 ──┤           ├── 1
     │   array   │
 3 ──┤  as ring  ├── 2
     └───────────┘
```

This one line is the heart of the whole topic. (It is the array version of the Circular Linked List, where the last node pointed back to head.)

---

## 3. Empty and Full Conditions

Your implementation uses `front = rear = -1` for an empty queue.

| State | Condition |
|---|---|
| **Empty** | `front == -1` |
| **One element** | `front == rear` (and not -1) |
| **Full** | `(rear + 1) % size == front` |

**Good design choice:** because "empty" is marked by `-1`, **all `size` slots can be used**. Many textbook versions start with `front = rear = 0` and must waste one slot to tell empty from full. Yours does not.

When the last element is removed (`front == rear`), both are reset to `-1`. This is the special case that keeps the empty/full conditions correct.

---

## 4. My Implementation

```python
class CircularQueue:
    def __init__(self, size):
        self.size = size
        self.items = [None] * size
        self.front = self.rear = -1

    def enqueue(self, value):
        if ((self.rear + 1) % self.size) == self.front:
            print("Queue is full.")
        elif self.front == -1:
            self.front = self.rear = 0
            self.items[self.rear] = value
        else:
            self.rear = (self.rear + 1) % self.size
            self.items[self.rear] = value

    def dequeue(self):
        if self.front == -1:
            print("Queue is Empty.")
        elif self.front == self.rear:
            print(self.items[self.front])
            self.items[self.front] = None
            self.front = self.rear = -1
        else:
            print(self.items[self.front])
            self.items[self.front] = None
            self.front = (self.front + 1) % self.size


cq = CircularQueue(5)
cq.enqueue(10)
cq.enqueue(20)
cq.enqueue(30)
cq.enqueue(40)
cq.enqueue(50)
cq.dequeue()
cq.enqueue(60)
cq.dequeue()
cq.dequeue()
cq.dequeue()
cq.dequeue()
cq.dequeue()
cq.dequeue()
```

---

## 5. Dry Run

| Step | Call | `items` | front | rear | Output |
|---|---|---|---|---|---|
| 1 | `enqueue(10)` | `[10, _, _, _, _]` | 0 | 0 | |
| 2–5 | `enqueue(20, 30, 40, 50)` | `[10, 20, 30, 40, 50]` | 0 | 4 | |
| 6 | `dequeue()` | `[_, 20, 30, 40, 50]` | 1 | 4 | `10` |
| 7 | `enqueue(60)` | `[60, 20, 30, 40, 50]` | 1 | **0** | |
| 8 | `dequeue()` | `[60, _, 30, 40, 50]` | 2 | 0 | `20` |
| 9 | `dequeue()` | `[60, _, _, 40, 50]` | 3 | 0 | `30` |
| 10 | `dequeue()` | `[60, _, _, _, 50]` | 4 | 0 | `40` |
| 11 | `dequeue()` | `[60, _, _, _, _]` | **0** | 0 | `50` |
| 12 | `dequeue()` (front == rear) | `[_, _, _, _, _]` | -1 | -1 | `60` |
| 13 | `dequeue()` | `[_, _, _, _, _]` | -1 | -1 | `Queue is Empty.` |

**Output:**
```
10
20
30
40
50
60
Queue is Empty.
```

Step 7 is the key moment: the array end was reached (`rear = 4`), so `rear` wrapped to index 0 and reused the slot freed by `10`. Step 11 shows `front` wrapping the same way: from 4 to 0.

The driver is a good test: it fills the queue completely, removes, wraps around, then drains it and underflows.

---

## 6. Code Review

I ran the original code on several cases. The core logic is **correct** (wrap-around, full check, empty check, reset to -1).

### What was done well ✅
- Wrap-around logic with `% self.size` is right for both `front` and `rear`.
- All slots are usable (no wasted slot).
- Clearing the slot (`items[front] = None`) after dequeue avoids stale data.
- The single-element case (`front == rear`) is handled separately and resets the queue properly.
- The driver exercises the wrap-around.

### Improvement 1 — `dequeue` prints instead of returning 🟠

`dequeue` prints the value, so the caller can't *use* it (`x = cq.dequeue()` gives `None`). A queue is useful because you process the removed element.

```python
r = c.dequeue()      # prints 1
print(r)             # None   ← value lost
```

### Improvement 2 — Errors are printed, not raised 🟠

"Queue is full." and "Queue is Empty." are only printed. The caller (the program) cannot detect or handle the problem. Raise exceptions instead. (Same lesson as Stack, Queue and Deque.)

### Improvement 3 — No validation of `size` 🟠

`CircularQueue(0)` is accepted and crashes later on `enqueue` with `ZeroDivisionError: integer modulo by zero`. Validate `size > 0` in `__init__`. (`size = 1` works correctly: tested.)

### Improvement 4 — Missing helpers 🟡

No `peek()`, `is_empty()`, `is_full()`, `__len__`, or a way to see the contents. These make the class testable and usable.

### Improvement 5 — Naming / encapsulation 🟡

`self.front`, `self.rear`, `self.items` are public, so outside code can corrupt them (`cq.front = 3`). Use `_front`, `_rear`, `_items`, and expose the state via methods.

---

## 7. Improved Implementation

```python
class QueueFullError(Exception):
    """Raised when enqueue is called on a full queue."""


class QueueEmptyError(Exception):
    """Raised when dequeue/peek is called on an empty queue."""


class CircularQueue:
    """Fixed-size circular queue using an array (list).

    front = index of the first element, rear = index of the last element.
    front == -1 means the queue is empty. All `size` slots can be used.
    """

    def __init__(self, size):
        if not isinstance(size, int) or size <= 0:
            raise ValueError("size must be a positive integer.")
        self._size = size
        self._items = [None] * size
        self._front = -1
        self._rear = -1

    def is_empty(self):
        return self._front == -1

    def is_full(self):
        return not self.is_empty() and (self._rear + 1) % self._size == self._front

    def enqueue(self, value):
        if self.is_full():
            raise QueueFullError("Queue is full.")
        if self.is_empty():
            self._front = self._rear = 0
        else:
            self._rear = (self._rear + 1) % self._size   # wrap around
        self._items[self._rear] = value

    def dequeue(self):
        if self.is_empty():
            raise QueueEmptyError("Queue is empty.")
        value = self._items[self._front]
        self._items[self._front] = None                  # clear the slot
        if self._front == self._rear:                    # last element removed
            self._front = self._rear = -1
        else:
            self._front = (self._front + 1) % self._size # wrap around
        return value

    def peek(self):
        if self.is_empty():
            raise QueueEmptyError("Queue is empty.")
        return self._items[self._front]

    def __len__(self):
        if self.is_empty():
            return 0
        return (self._rear - self._front) % self._size + 1

    def to_list(self):
        """Elements from front to rear (without removing them)."""
        return [self._items[(self._front + i) % self._size] for i in range(len(self))]

    def __repr__(self):
        return (f"CircularQueue(front -> rear: {self.to_list()}, "
                f"capacity={self._size}, front={self._front}, rear={self._rear})")
```

### Two formulas worth remembering

```python
# number of elements
(rear - front) % size + 1          # when the queue is not empty

# i-th element from the front
items[(front + i) % size]
```

### Running your driver on the new class

```
10
20
30
40
50
60
Queue is empty.
```

Same output, but now `dequeue` **returns** the value, and the last line comes from a caught `QueueEmptyError`.

### Testing done

- Your exact driver (wrap-around, drain, underflow)
- Enqueue on a full queue → `QueueFullError`
- Dequeue / peek on an empty queue → `QueueEmptyError`
- `size` = 0, negative, `"x"`, `2.5` → `ValueError`
- `size = 1` (full after one element; reuse after dequeue)
- **Randomized test:** 5,000 random enqueue/dequeue operations on capacities 1, 2, 3 and 7, compared against Python's `collections.deque`. All matched.

---

## 8. Alternative: Using a `count`

Instead of `-1` markers, store the **number of elements**. Only `front` and `count` are needed, and `rear` is calculated:

```python
rear = (front + count) % size     # next free slot
```

```python
class CountCircularQueue:
    def __init__(self, size):
        if not isinstance(size, int) or size <= 0:
            raise ValueError("size must be a positive integer.")
        self._size = size
        self._items = [None] * size
        self._front = 0
        self._count = 0

    def enqueue(self, value):
        if self._count == self._size:
            raise QueueFullError("Queue is full.")
        rear = (self._front + self._count) % self._size
        self._items[rear] = value
        self._count += 1

    def dequeue(self):
        if self._count == 0:
            raise QueueEmptyError("Queue is empty.")
        value = self._items[self._front]
        self._items[self._front] = None
        self._front = (self._front + 1) % self._size
        self._count -= 1
        return value
```

| | `-1` markers (yours) | `count` |
|---|---|---|
| Variables | `front`, `rear` | `front`, `count` |
| Empty | `front == -1` | `count == 0` |
| Full | `(rear + 1) % size == front` | `count == size` |
| Special case on last removal | Yes (reset to -1) | **No** |
| Simplicity | More branches | **Fewer branches** |

Both are correct (both passed the randomized test). The `count` version is simpler to get right; the `-1` version is the classic textbook form and good for exams/interviews.

Both classes are in `circular_queue.py`.

---

## 9. Complexity

| Operation | Time | Space |
|---|---|---|
| `enqueue` | **O(1)** | O(1) |
| `dequeue` | **O(1)** | O(1) |
| `peek`, `is_empty`, `is_full`, `len` | **O(1)** | O(1) |
| Whole structure | | O(size), fixed |

Unlike the earlier list-based queue (where `pop(0)` was O(n)), **nothing is shifted**: only the `front` / `rear` indexes move. That is why a circular queue is O(1) for both operations with a plain array.

---

## 10. Applications

| Use | Why a circular queue fits |
|---|---|
| **Buffers** (keyboard, audio, video streaming) | Fixed memory; old slots are reused continuously |
| **CPU scheduling** (round-robin) | Processes take turns in a cycle |
| **Traffic lights** | States repeat in a loop |
| **Producer–consumer problems** | Fixed-size shared buffer between two threads |
| **Network packet buffers** | Bounded memory, FIFO order |
| **Fixed-size "last N" history** | Keep only the most recent items |

---

## 11. Common Mistakes

1. **Forgetting `% size`** when moving `front` or `rear` → `IndexError` at the end of the array.
2. **Not resetting to `-1`** after removing the last element → `front` and `rear` keep moving, and the queue may look full or wrongly empty.
3. **Wrong full check** (`rear == size - 1`) → that's the linear queue condition, not the circular one.
4. **Mixing up the three states** (empty, one element, full) in the same `if` chain.
5. **Printing instead of returning/raising** → the caller can't use the result.
6. **Not validating `size`** → `size = 0` crashes with `ZeroDivisionError`.
7. **Confusing `rear` with "next free slot":** in this design `rear` is the **last filled** index.

---

## 12. Practice Problems

**Basic**
- Add `peek()`, `is_full()`, `is_empty()`, `__len__`
- Print the queue from front to rear without removing anything
- Enqueue on a full queue: **overwrite the oldest** element instead of raising an error (a "ring buffer")

**Intermediate**
- Rewrite your class with `count` instead of `-1` markers
- Implement a **Circular Deque** (insert and delete at both ends, wrapping both ways)
- Implement a **moving average** over the last `k` values using a circular queue
- Simulate **round-robin scheduling** with a time quantum

**LeetCode**
- 622 — Design Circular Queue
- 641 — Design Circular Deque
- 346 — Moving Average from Data Stream
- 933 — Number of Recent Calls

---

## Quick Summary

- A circular queue reuses freed array slots by wrapping indexes with `% size`.
- Your design (`front = rear = -1` for empty) is clean and wastes no slot.
- Key moments: first enqueue (`front = rear = 0`), wrap-around (`(rear + 1) % size`), and last dequeue (reset to `-1`).
- Fixes: return values from `dequeue`, raise exceptions instead of printing, validate `size`, add `peek` / `is_empty` / `is_full` / `len`.
- Next topic: **Priority Queue**, or **Trees**.
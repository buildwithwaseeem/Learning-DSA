# Singly Linked List (SLL) in Python — Learning Notes

> **Day topic:** Singly Linked List (SLL)
> **Language:** Python 3
> **Operations covered:** Insert at beginning, insert at end, insert after a value, delete by value, traversal/print

---

## Table of Contents

1. [What is a Linked List?](#1-what-is-a-linked-list)
2. [Node and SLL Class — Building Blocks](#2-node-and-sll-class--building-blocks)
3. [Operations Explained](#3-operations-explained)
4. [Dry Run of the Driver Code](#4-dry-run-of-the-driver-code)
5. [Code Review: Bugs Found in My Version](#5-code-review-bugs-found-in-my-version)
6. [Improved Implementation](#6-improved-implementation)
7. [Time and Space Complexity](#7-time-and-space-complexity)
8. [Array vs Linked List](#8-array-vs-linked-list)
9. [Common Mistakes and Pointers to Remember](#9-common-mistakes-and-pointers-to-remember)
10. [Practice Problems](#10-practice-problems)

---

## 1. What is a Linked List?

A **linked list** is a linear data structure where elements (called **nodes**) are *not* stored in contiguous memory. Each node stores:

- `data` — the actual value
- `next` — a reference (pointer) to the next node

The last node's `next` is `None` (null), which marks the end of the list.

```
head
  │
  ▼
┌────┬───┐   ┌────┬───┐   ┌────┬───┐   ┌────┬──────┐
│ 4  │ ●─┼──▶│ 10 │ ●─┼──▶│ 20 │ ●─┼──▶│ 30 │ None │
└────┴───┘   └────┴───┘   └────┴───┘   └────┴──────┘
```

**Key idea:** We only keep the `head`. To reach any node, we must walk from the head one node at a time. If we lose `head`, we lose the whole list.

---

## 2. Node and SLL Class — Building Blocks

```python
class Node:
    def __init__(self, info, next=None):
        self.data = info      # value stored in node
        self.next = next      # link to next node (None by default)

class SLL:
    def __init__(self, head=None):
        self.head = head      # empty list => head is None
```

| Concept | Meaning |
|---|---|
| `Node` | One element of the list |
| `SLL` | Manager class which holds the `head` and all operations |
| `head` | Entry point of the list |
| `None` | End marker / empty list |

---

## 3. Operations Explained

### 3.1 `insertAtBeg(value)` — Insert at Beginning

```python
def insertAtBeg(self, value):
    temp = Node(value)
    temp.next = self.head   # step 1: new node points to old head
    self.head = temp        # step 2: head now points to new node
```

**Order matters!** If you do step 2 first, you lose the old list.

```
Before:  head → [10] → [20]
Step 1:  [4] → [10] → [20]       (temp.next = head)
Step 2:  head → [4] → [10] → [20]
```

Works even on an empty list (`temp.next` becomes `None`). **Time: O(1)**

---

### 3.2 `insertAtEnd(value)` — Insert at End

```python
def insertAtEnd(self, value):
    temp = Node(value)
    if self.head != None:
        t1 = self.head
        while t1.next != None:     # stop at LAST node
            t1 = t1.next
        t1.next = temp
    else:
        self.head = temp           # empty list case
```

- Condition is `t1.next != None` (not `t1 != None`) because we need to **stop on the last node**, not go past it.
- **Time: O(n)** — we traverse the whole list.

---

### 3.3 `insertInMid(value, x)` — Insert After Node with Value `x`

```python
def insertInMid(self, value, x):
    temp = Node(value)
    t1 = self.head
    while(t1.next != None):
        if(t1.data == x):
            temp.next = t1.next    # new node points to the next one
            t1.next = temp         # previous node points to new node
        t1 = t1.next
```

```
Insert 40 after 20:

[10] → [20] → [30]
         │
         ├─ temp.next = 20.next   →  [40] → [30]
         └─ 20.next = temp        →  [20] → [40] → [30]
```

Link the **new node's `next` first**, then re-link the previous node. (Same rule as before: never break the chain before saving it.)

⚠️ This version has bugs — see [Section 5](#5-code-review-bugs-found-in-my-version).

---

### 3.4 `deleteLL(value)` — Delete by Value

Core logic: keep a `prev` pointer one step behind `t1`. When `t1` holds the target, bypass it with `prev.next = t1.next`.

```
Delete 20:

[4] → [10] → [20] → [40]
        prev    t1
Result: [4] → [10] ───────→ [40]      (prev.next = t1.next)
```

Three cases exist: **head**, **middle**, **last** node.

⚠️ This version has a serious bug in the middle-node case — see [Section 5](#5-code-review-bugs-found-in-my-version).

---

### 3.5 `printLL()` — Traversal

```python
def printLL(self):
    t1 = self.head
    while t1 != None:      # go till we fall off the end
        print(t1.data)
        t1 = t1.next
```

Here the condition is `t1 != None` (we want to visit the last node too). **Time: O(n)**

> **Rule of thumb:**
> `while t1.next != None` → stop **at** the last node (needed when you modify the last link).
> `while t1 != None` → go **through** every node (needed for reading).

---

## 4. Dry Run of the Driver Code

```python
obj = SLL()
obj.insertAtEnd(10)
obj.insertAtEnd(20)
obj.insertAtEnd(30)
obj.insertAtBeg(4)
obj.insertInMid(40, 20)
obj.deleteLL(30)
obj.printLL()
```

| Step | Call | List state |
|---|---|---|
| 1 | `SLL()` | `None` |
| 2 | `insertAtEnd(10)` | `10` |
| 3 | `insertAtEnd(20)` | `10 → 20` |
| 4 | `insertAtEnd(30)` | `10 → 20 → 30` |
| 5 | `insertAtBeg(4)` | `4 → 10 → 20 → 30` |
| 6 | `insertInMid(40, 20)` | `4 → 10 → 20 → 40 → 30` |
| 7 | `deleteLL(30)` | `4 → 10 → 20 → 40` |

**Output:**
```
4
10
20
40
```

The output is correct for this input, but only because `30` happened to be the **last** node. Some other inputs break the code (next section).

---

## 5. Code Review: Bugs Found in My Version

I tested the original code. Here is what I found.

### Bug 1 — `deleteLL` deletes a middle node and cuts the rest of the list (critical)

```python
while(t1.next != None):
    if(t1.data == value):
        prev.next = t1.next
        break                      # exits loop...
    ...
if(t1.data == value):              # ...but t1 STILL holds the deleted value
    prev.next = None               # truncates the list!
```

**Proof:** list `4 → 10 → 20 → 40`, call `deleteLL(10)` → the result is `[4]`. Nodes `20` and `40` are lost.

The final `if` was meant only for the *last-node* case, but it also fires after `break`.

### Bug 2 — `deleteLL` does not return after deleting the head

After `self.head = t1.next`, execution continues into the loop and the trailing `if`. It does not corrupt the list by luck, but it is unnecessary work and confusing. Add a `return`.

### Bug 3 — `insertInMid` never checks the last node

The loop condition `t1.next != None` stops before the last node, so `insertInMid(99, 30)` (where `30` is last) does **nothing**.

### Bug 4 — `insertInMid` has no `break`

After inserting, the code moves to the new node and keeps going. If `x` occurs multiple times, the value is inserted multiple times.

### Bug 5 — Empty list crashes

`insertInMid` and `deleteLL` do `self.head.next` / `t1.data` with `t1 = None` → `AttributeError`.

### Bug 6 — No feedback when value is not found

Both methods fail silently. Better to return `True` / `False`.

### Summary table

| # | Method | Issue | Severity |
|---|---|---|---|
| 1 | `deleteLL` | Truncates list when deleting middle node | 🔴 High |
| 2 | `deleteLL` | Missing `return` after head deletion | 🟡 Low |
| 3 | `insertInMid` | Last node never checked | 🟠 Medium |
| 4 | `insertInMid` | No `break`, duplicate insertions | 🟠 Medium |
| 5 | both | Crash on empty list | 🟠 Medium |
| 6 | both | Silent failure on missing value | 🟡 Low |

---

## 6. Improved Implementation

All bugs fixed, PEP 8 naming, returns `True`/`False` for success. Tested for head, middle, last, not-found and empty list cases.

```python
class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next


class SLL:
    def __init__(self):
        self.head = None

    # ---------- insertion ----------
    def insert_at_beg(self, value):
        self.head = Node(value, self.head)

    def insert_at_end(self, value):
        new = Node(value)
        if self.head is None:
            self.head = new
            return
        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = new

    def insert_after(self, x, value):
        """Insert `value` after the first node containing `x`."""
        cur = self.head
        while cur:                       # checks last node too
            if cur.data == x:
                cur.next = Node(value, cur.next)
                return True              # stop after first match
            cur = cur.next
        return False                     # x not found / empty list

    # ---------- deletion ----------
    def delete(self, value):
        """Delete the first node containing `value`."""
        if self.head is None:            # empty list
            return False
        if self.head.data == value:      # head case
            self.head = self.head.next
            return True
        prev, cur = self.head, self.head.next
        while cur:                       # middle + last case
            if cur.data == value:
                prev.next = cur.next     # works for last node too
                return True
            prev, cur = cur, cur.next
        return False                     # not found

    # ---------- utility ----------
    def to_list(self):
        out, cur = [], self.head
        while cur:
            out.append(cur.data)
            cur = cur.next
        return out

    def print_ll(self):
        if self.head is None:
            print("None")
            return
        print(" -> ".join(map(str, self.to_list())) + " -> None")


if __name__ == "__main__":
    s = SLL()
    for v in (10, 20, 30):
        s.insert_at_end(v)
    s.insert_at_beg(4)
    s.insert_after(20, 40)
    s.print_ll()                 # 4 -> 10 -> 20 -> 40 -> 30 -> None
    s.delete(10); s.print_ll()   # middle: 4 -> 20 -> 40 -> 30 -> None
    s.delete(4);  s.print_ll()   # head:   20 -> 40 -> 30 -> None
    s.delete(30); s.print_ll()   # last:   20 -> 40 -> None
    print(s.delete(99))          # False (not found)
```

### Why `delete` works for all cases

The trick is **handling the head separately**, then starting `prev = head`, `cur = head.next`. Now `prev` always exists, and `prev.next = cur.next` handles middle **and** last nodes without any special `if` after the loop.

---

## 7. Time and Space Complexity

| Operation | Time | Space | Reason |
|---|---|---|---|
| Insert at beginning | **O(1)** | O(1) | Only `head` changes |
| Insert at end | **O(n)** | O(1) | Must walk to the last node |
| Insert after value | **O(n)** | O(1) | Search for `x` first |
| Delete by value | **O(n)** | O(1) | Search for the value first |
| Traversal / print | **O(n)** | O(1) | Visit every node |
| Access by index | **O(n)** | O(1) | No random access |

> **Optimization idea:** keep a `tail` pointer in the class → `insert_at_end` becomes O(1).

---

## 8. Array vs Linked List

| Feature | Array / Python list | Linked List |
|---|---|---|
| Memory layout | Contiguous | Scattered, connected by pointers |
| Access by index | O(1) | O(n) |
| Insert/delete at beginning | O(n) | **O(1)** |
| Insert/delete in middle (given the node) | O(n) | **O(1)** |
| Extra memory | None | One pointer per node |
| Size | Resizing needed | Grows dynamically |

---

## 9. Common Mistakes and Pointers to Remember

1. **Link new node first, then re-link old one.** Otherwise the rest of the list is lost.
2. **Always handle the empty list** (`head is None`) before accessing `head.next` or `head.data`.
3. **Handle head deletion separately** — `prev` does not exist yet.
4. **`t1.next != None` vs `t1 != None`** — choose based on whether you need to stop *at* the last node or *pass through* all nodes.
5. **Use `break` / `return`** after the operation is done, otherwise the loop keeps going.
6. **Test with 3 positions:** head, middle, last (and empty list, and value-not-found).
7. **Never lose `head`** — always use a temporary pointer (`t1`) for traversal.

---

## 10. Practice Problems

**Basic**
- Count the number of nodes in the SLL
- Search for a value and return its position
- Insert at a given index
- Delete the first node / last node
- Print the list in a single line like `4 -> 10 -> None`

**Intermediate**
- Reverse a linked list (iterative)
- Find the middle node (slow/fast pointer)
- Delete the nth node from the end
- Remove duplicates from a list
- Detect a cycle (Floyd's algorithm)

**LeetCode**
- 206 — Reverse Linked List
- 21 — Merge Two Sorted Lists
- 876 — Middle of the Linked List
- 141 — Linked List Cycle
- 19 — Remove Nth Node From End of List
- 203 — Remove Linked List Elements

---

## Quick Summary

- A linked list is a chain of nodes; the `head` is the only entry point.
- Insertion at the beginning is O(1); everything involving search or the end is O(n).
- Most bugs come from **edge cases**: empty list, head, last node, value not found.
- Next topic: **Doubly Linked List (DLL)** and **Circular Linked List**.
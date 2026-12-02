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

# -----------------------------------------------------------------------------
# Doubly Linked List (DLL) in Python — Learning Notes

> **Day topic:** Doubly Linked List (DLL)
> **Language:** Python 3
> **Operations covered:** Insert at beginning, insert at end, insert after a value, delete by value, forward traversal
> **Previous topic:** Singly Linked List (SLL)

---

## Table of Contents

1. [What is a Doubly Linked List?](#1-what-is-a-doubly-linked-list)
2. [SLL vs DLL](#2-sll-vs-dll)
3. [Node and DLL Class](#3-node-and-dll-class)
4. [Operations Explained](#4-operations-explained)
5. [Dry Run of the Driver Code](#5-dry-run-of-the-driver-code)
6. [Code Review: Bugs Found in My Version](#6-code-review-bugs-found-in-my-version)
7. [Improved Implementation](#7-improved-implementation)
8. [Time and Space Complexity](#8-time-and-space-complexity)
9. [Pointer Rules and Common Mistakes](#9-pointer-rules-and-common-mistakes)
10. [Practice Problems](#10-practice-problems)

---

## 1. What is a Doubly Linked List?

In a DLL every node stores **two** links:

- `next` → the node after it
- `prev` → the node before it

```
        head
          │
          ▼
None ◀─ [ 5 ] ⇄ [ 10 ] ⇄ [ 20 ] ⇄ [ 30 ] ─▶ None
```

- `head.prev` is always `None`
- `last.next` is always `None`

Because of `prev`, we can move **both forward and backward**, and we can delete a node if we only have a reference to that node (no need for a separate `prev` tracker like in SLL).

---

## 2. SLL vs DLL

| Feature | SLL | DLL |
|---|---|---|
| Links per node | 1 (`next`) | 2 (`next`, `prev`) |
| Traversal | Forward only | Forward and backward |
| Delete a given node | Needs `prev` pointer tracking | `node.prev` is already available |
| Memory per node | Less | More (extra pointer) |
| Pointer updates per insert/delete | Fewer | More (error-prone!) |

**Main lesson:** in DLL, every insert or delete must update **both** directions. Forgetting one side is the most common bug.

---

## 3. Node and DLL Class

```python
class Node:
    def __init__(self, value=None):
        self.data = value
        self.next = None
        self.prev = None

class DLL:
    def __init__(self):
        self.head = None
```

---

## 4. Operations Explained

### 4.1 `insertAtBeg(value)`

```python
def insertAtBeg(self, value):
    temp = Node(value)
    if self.head == None:        # empty list
        self.head = temp
        return
    temp.next = self.head        # 1. new -> old head
    self.head.prev = temp        # 2. old head <- new
    self.head = temp             # 3. head moves to new
```

```
Before:      head → [10] ⇄ [20]
After 1+2:   [5] ⇄ [10] ⇄ [20]
After 3:     head → [5] ⇄ [10] ⇄ [20]
```

**O(1).** Do step 3 last, otherwise you lose the old head.

---

### 4.2 `insertAtEnd(value)`

```python
def insertAtEnd(self, value):
    temp = Node(value)
    if self.head == None:
        self.head = temp
        return
    t = self.head
    while t.next != None:        # stop AT last node
        t = t.next
    t.next = temp                # last -> new
    temp.prev = t                # last <- new
```

**O(n)** (walk to the end). Keeping a `tail` pointer would make it O(1).

---

### 4.3 `insertAtMid(value, x)` — insert after node with value `x`

```python
def insertAtMid(self, value, x):
    t = self.head
    while t.next != None:
        if t.data == x:
            break
        else:
            t = t.next
    temp = Node(value)
    temp.next = t.next
    t.next.prev = temp
    t.next = temp
    temp.prev = t
```

**4 pointer changes** (this is the heart of DLL):

```
Insert 50 after 20:

   [10] ⇄ [20] ⇄ [30]
           t

1. temp.next = t.next        → 50 points forward to 30
2. t.next.prev = temp        → 30 points back to 50
3. t.next = temp             → 20 points forward to 50
4. temp.prev = t             → 50 points back to 20

   [10] ⇄ [20] ⇄ [50] ⇄ [30]
```

**Order matters:** steps 1 and 2 use `t.next`, so they must run **before** step 3 changes it.

⚠️ This version crashes in several cases — see [Section 6](#6-code-review-bugs-found-in-my-version).

---

### 4.4 `DelDLL(value)` — delete by value

Three cases:

| Case | What to do |
|---|---|
| Head | `head = head.next`, `head.prev = None` |
| Middle | `t.prev.next = t.next` and `t.next.prev = t.prev` |
| Last | `t.prev.next = None` |

```
Delete 20 (middle):

[10] ⇄ [20] ⇄ [30]

t.prev.next = t.next   →  10 skips 20, points to 30
t.next.prev = t.prev   →  30 skips 20, points back to 10

[10] ⇄ [30]
```

⚠️ Head case crashes for a single-node list — see Section 6.

---

### 4.5 `printDLL()`

```python
def printDLL(self):
    t1 = self.head
    while t1 != None:
        print(t1.data, end=" <--> ")
        t1 = t1.next
```

Works, but prints a trailing ` <--> ` and no newline. Cosmetic issue only.

---

## 5. Dry Run of the Driver Code

```python
obj = DLL()
obj.insertAtEnd(10)
obj.insertAtEnd(20)
obj.insertAtEnd(30)
obj.insertAtEnd(40)
obj.insertAtBeg(5)
obj.insertAtMid(50, 20)
obj.insertAtMid(50, 30)
obj.DelDLL(5)
obj.DelDLL(50)
obj.DelDLL(40)
obj.printDLL()
```

| Step | Call | List state |
|---|---|---|
| 1–4 | `insertAtEnd` 10, 20, 30, 40 | `10 ⇄ 20 ⇄ 30 ⇄ 40` |
| 5 | `insertAtBeg(5)` | `5 ⇄ 10 ⇄ 20 ⇄ 30 ⇄ 40` |
| 6 | `insertAtMid(50, 20)` | `5 ⇄ 10 ⇄ 20 ⇄ 50 ⇄ 30 ⇄ 40` |
| 7 | `insertAtMid(50, 30)` | `5 ⇄ 10 ⇄ 20 ⇄ 50 ⇄ 30 ⇄ 50 ⇄ 40` |
| 8 | `DelDLL(5)` (head) | `10 ⇄ 20 ⇄ 50 ⇄ 30 ⇄ 50 ⇄ 40` |
| 9 | `DelDLL(50)` (middle, **first** 50 only) | `10 ⇄ 20 ⇄ 30 ⇄ 50 ⇄ 40` |
| 10 | `DelDLL(40)` (last) | `10 ⇄ 20 ⇄ 30 ⇄ 50` |

**Output:**
```
10 <--> 20 <--> 30 <--> 50 <-->
```

Good test design: the driver covers head, middle and last deletion, and a duplicate value (`50` appears twice, only the first is removed).

---

## 6. Code Review: Bugs Found in My Version

I ran the original code on edge cases. The driver works, but these inputs crash:

| # | Method | Input | Result |
|---|---|---|---|
| 1 | `insertAtMid` | `x` is the **last** node, e.g. `[1,2,3]`, `insertAtMid(9, 3)` | `AttributeError` 🔴 |
| 2 | `insertAtMid` | `x` **not found** | `AttributeError` 🔴 |
| 3 | `insertAtMid` | empty list | `AttributeError` 🔴 |
| 4 | `DelDLL` | single-node list, delete that node | `AttributeError` 🔴 |
| 5 | `DelDLL` | value not found | silent, no message 🟡 |

### Why they happen

**Bugs 1–3 (`insertAtMid`):** the loop stops when `t.next == None`, so `t` is the last node. Then `t.next.prev = temp` becomes `None.prev` → crash. The code also never checks whether `x` was really found: when the loop ends without a `break`, it inserts after the last node anyway (or crashes). For an empty list, `t.next` itself is `None.next`.

**Bug 4 (`DelDLL`):** deleting the head does `self.head = t.next` (which is `None` for a single node) and then `self.head.prev = None` → `None.prev`.

**Fix pattern for all of them:** guard every `x.next.prev = ...` or `x.prev.next = ...` with `if x.next:` / `if x.prev:`. The last node has no next, and the first node has no prev.

### What was done well

- Head, middle and last cases of delete are all handled separately and correctly.
- The empty-list check in `DelDLL` is present.
- `insertAtMid` uses `break`, so only the first match is used (this was a bug in the SLL version, and it's fixed here).
- Correct order of the four pointer updates in `insertAtMid`.

---

## 7. Improved Implementation

All edge cases fixed. Tested on: empty list, single node, head, middle, last, value not found, and forward + reverse traversal to verify that `prev` links are correct.

```python
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


class DLL:
    def __init__(self):
        self.head = None

    # ---------- insertion ----------
    def insert_at_beg(self, value):
        new = Node(value)
        if self.head is not None:
            new.next = self.head
            self.head.prev = new
        self.head = new

    def insert_at_end(self, value):
        new = Node(value)
        if self.head is None:
            self.head = new
            return
        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = new
        new.prev = cur

    def insert_after(self, x, value):
        """Insert `value` after the first node containing `x`."""
        cur = self.head
        while cur and cur.data != x:     # visits the last node too
            cur = cur.next
        if cur is None:                  # empty list or x not found
            return False
        new = Node(value)
        new.prev = cur
        new.next = cur.next
        if cur.next:                     # only if cur is NOT the last node
            cur.next.prev = new
        cur.next = new
        return True

    # ---------- deletion ----------
    def delete(self, value):
        """Delete the first node containing `value`."""
        cur = self.head
        while cur and cur.data != value:
            cur = cur.next
        if cur is None:                  # empty list or not found
            return False
        if cur.prev:                     # not head
            cur.prev.next = cur.next
        else:                            # head
            self.head = cur.next
        if cur.next:                     # not last
            cur.next.prev = cur.prev
        return True

    # ---------- traversal ----------
    def to_list(self):
        out, cur = [], self.head
        while cur:
            out.append(cur.data)
            cur = cur.next
        return out

    def to_list_reverse(self):
        """Walk to the tail, then back using prev (DLL's superpower)."""
        if self.head is None:
            return []
        cur = self.head
        while cur.next:
            cur = cur.next
        out = []
        while cur:
            out.append(cur.data)
            cur = cur.prev
        return out

    def print_dll(self):
        if self.head is None:
            print("Empty list")
        else:
            print(" <-> ".join(map(str, self.to_list())))
```

### Why `delete` is shorter now

Instead of 3 separate cases with different loops, we **find the node first**, then fix links with two small `if` checks:

- `if cur.prev` → there is a node before it, so update its `next`; otherwise `cur` was the head.
- `if cur.next` → there is a node after it, so update its `prev`; otherwise `cur` was the last node.

That single pattern covers head, middle, last and single-node deletion.

### Verification output

```
insert/delete scenario  →  10 <-> 20 <-> 30 <-> 50
reverse traversal       →  [50, 30, 20, 10]     (prev links are correct)
insert_after(last node) →  [1, 2, 3, 9]  /  reverse [9, 3, 2, 1]
delete only node        →  [] , head = None
delete 2 then 3         →  [1, 3] then [1]
not found / empty       →  False
```

---

## 8. Time and Space Complexity

| Operation | Time | Space |
|---|---|---|
| Insert at beginning | **O(1)** | O(1) |
| Insert at end | O(n) — O(1) with a `tail` pointer | O(1) |
| Insert after value | O(n) to find, O(1) to link | O(1) |
| Delete by value | O(n) to find, O(1) to unlink | O(1) |
| Delete a node when you already hold a reference to it | **O(1)** | O(1) |
| Traversal (forward or backward) | O(n) | O(1) |

Extra memory: one more pointer (`prev`) per node compared to SLL.

---

## 9. Pointer Rules and Common Mistakes

1. **Every link change has two sides.** If `A.next = B`, then also `B.prev = A`.
2. **Insert:** set the new node's own pointers first (`new.prev`, `new.next`), then update the neighbours.
3. **Never write `x.next.prev` or `x.prev.next` without checking `x.next` / `x.prev` is not `None`.**
4. **Always test:** empty list, single node, head, middle, last, value not found.
5. **Check with reverse traversal.** If forward print looks right but reverse is wrong, a `prev` pointer is broken.
6. **Don't lose the head.** Use a temp pointer (`t` / `cur`) for traversal.
7. **Loop conditions:** `while t.next` stops **at** the last node; `while t` goes **past** it. Choose deliberately.

---

## 10. Practice Problems

**Basic**
- Print the list in reverse using `prev`
- Count nodes and return the length
- Insert at a given index
- Delete the first node / last node
- Search a value and return its index

**Intermediate**
- Reverse a DLL (swap `next` and `prev` of each node)
- Delete all occurrences of a value
- Insert **before** a given value
- Check whether the list is a palindrome (compare from both ends)
- Add a `tail` pointer and make `insert_at_end` O(1)

**Challenge**
- Implement a **Circular Doubly Linked List**
- Build an **LRU Cache** (DLL + hash map), LeetCode 146
- Flatten a Multilevel Doubly Linked List, LeetCode 430

---

## Quick Summary

- A DLL node has `prev` and `next`, so we can move both ways and unlink a node in O(1) once we have it.
- Every insert/delete must update **both** directions.
- Crashes come from edge cases: `None.prev` / `None.next` on the first or last node.
- Next topic: **Circular Linked List**.

#------------------------------------------------------------------------------
# Circular Linked List (CLL) in Python — Learning Notes

> **Topic:** Circular Singly Linked List
> **Language:** Python 3
> **Previous topics:** SLL, DLL

---

## Table of Contents

1. [What is a Circular Linked List?](#1-what-is-a-circular-linked-list)
2. [Key Difference: The Loop Condition](#2-key-difference-the-loop-condition)
3. [Implementation](#3-implementation)
4. [Operations Explained](#4-operations-explained)
5. [Dry Run](#5-dry-run)
6. [Complexity](#6-complexity)
7. [Common Mistakes](#7-common-mistakes)
8. [Where is it Used?](#8-where-is-it-used)
9. [Practice Problems](#9-practice-problems)

---

## 1. What is a Circular Linked List?

It is a linked list where the **last node points back to the head** instead of `None`. So there is no `None` at the end — the list forms a circle.

```
        ┌──────────────────────────────┐
        ▼                              │
head → [10] → [20] → [30] ─────────────┘
```

| | SLL | Circular LL |
|---|---|---|
| Last node's `next` | `None` | `head` |
| End of list is detected by | `node.next == None` | `node.next is head` |
| Can reach every node from any node | No | **Yes** |
| Infinite loop risk | No | **Yes**, if you use the SLL loop condition |

A one-node circular list points to itself: `head.next is head`.

---

## 2. Key Difference: The Loop Condition

This is the **most important lesson** of this topic.

```python
# SLL traversal — STOPS at None
while t != None:
    ...

# Circular list — this would run FOREVER (there is no None)
while t != None:      # ❌ infinite loop
    ...
```

Correct patterns for circular lists:

```python
# Pattern 1: stop AT the last node
last = head
while last.next is not head:
    last = last.next

# Pattern 2: do-while style (visit every node once)
cur = head
while True:
    # use cur.data
    cur = cur.next
    if cur is head:
        break
```

Python has no `do-while`, so we use `while True` + `break`. We need this because `head` itself must be visited **first**, so we can't test `cur is head` before the first step.

---

## 3. Implementation

```python
class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next


class CLL:
    """Circular Singly Linked List (last node points back to head)."""

    def __init__(self):
        self.head = None

    def _last(self):
        cur = self.head
        while cur.next is not self.head:
            cur = cur.next
        return cur

    # ---------- insertion ----------
    def insert_at_beg(self, value):
        new = Node(value)
        if self.head is None:
            new.next = new            # points to itself
        else:
            last = self._last()
            new.next = self.head
            last.next = new           # keep the circle closed
        self.head = new

    def insert_at_end(self, value):
        new = Node(value)
        if self.head is None:
            new.next = new
            self.head = new
            return
        last = self._last()
        last.next = new
        new.next = self.head

    def insert_after(self, x, value):
        if self.head is None:
            return False
        cur = self.head
        while True:
            if cur.data == x:
                cur.next = Node(value, cur.next)
                return True
            cur = cur.next
            if cur is self.head:      # full circle, x not found
                return False

    # ---------- deletion ----------
    def delete(self, value):
        if self.head is None:
            return False
        if self.head.data == value:           # head case
            if self.head.next is self.head:   # only one node
                self.head = None
            else:
                last = self._last()
                self.head = self.head.next
                last.next = self.head         # re-close the circle
            return True
        prev, cur = self.head, self.head.next
        while cur is not self.head:           # middle / last case
            if cur.data == value:
                prev.next = cur.next
                return True
            prev, cur = cur, cur.next
        return False

    # ---------- traversal ----------
    def to_list(self):
        if self.head is None:
            return []
        out, cur = [], self.head
        while True:
            out.append(cur.data)
            cur = cur.next
            if cur is self.head:
                return out

    def print_cll(self):
        if self.head is None:
            print("Empty list")
            return
        print(" -> ".join(map(str, self.to_list())) + f" -> (back to {self.head.data})")


if __name__ == "__main__":
    obj = CLL()
    obj.insert_at_end(10)
    obj.insert_at_end(20)
    obj.insert_at_end(30)
    obj.insert_at_beg(5)
    obj.insert_after(20, 25)
    obj.print_cll()                 # 5 -> 10 -> 20 -> 25 -> 30 -> (back to 5)
    obj.delete(5);  obj.print_cll() # 10 -> 20 -> 25 -> 30 -> (back to 10)
    obj.delete(25); obj.print_cll() # 10 -> 20 -> 30 -> (back to 10)
    obj.delete(30); obj.print_cll() # 10 -> 20 -> (back to 10)
```

**Output**
```
5 -> 10 -> 20 -> 25 -> 30 -> (back to 5)
10 -> 20 -> 25 -> 30 -> (back to 10)
10 -> 20 -> 30 -> (back to 10)
10 -> 20 -> (back to 10)
```

The same code is also saved as `circular_ll.py`, tested on: empty list, single node, head, middle, last, value not found.

---

## 4. Operations Explained

### 4.1 Insert at Beginning

Two links change: the **new node → old head**, and the **last node → new node**. Then `head = new`.

```
Before:  head → [10] → [20] ─┐
                ▲            │
                └────────────┘

After:   head → [5] → [10] → [20] ─┐
                 ▲                 │
                 └─────────────────┘
```

If you only update `head` and forget `last.next = new`, the last node still points to the old head and the circle is **broken**: the new node is not part of the loop.

### 4.2 Insert at End

`last.next = new` and `new.next = head`. Head does not change.

### 4.3 Insert After a Value

Same as SLL: `cur.next = Node(value, cur.next)` (the new node takes over `cur`'s old next, then `cur` points to it). The only difference is the stopping condition: if we come back to `head`, then `x` is not in the list.

### 4.4 Delete

| Case | Action |
|---|---|
| Only one node | `head = None` |
| Head (more nodes) | find `last`, `head = head.next`, `last.next = head` |
| Middle or last | `prev.next = cur.next` |

The **head case** is special: removing the head also means the last node must point to the new head, otherwise the circle still contains the deleted node.

---

## 5. Dry Run

| Step | Call | List |
|---|---|---|
| 1 | `insert_at_end(10)` | `10 ↺` (points to itself) |
| 2 | `insert_at_end(20)` | `10 → 20 ↺` |
| 3 | `insert_at_end(30)` | `10 → 20 → 30 ↺` |
| 4 | `insert_at_beg(5)` | `5 → 10 → 20 → 30 ↺` |
| 5 | `insert_after(20, 25)` | `5 → 10 → 20 → 25 → 30 ↺` |
| 6 | `delete(5)` (head) | `10 → 20 → 25 → 30 ↺` |
| 7 | `delete(25)` (middle) | `10 → 20 → 30 ↺` |
| 8 | `delete(30)` (last) | `10 → 20 ↺` |

`↺` means the last node points back to head.

---

## 6. Complexity

| Operation | Time | Space |
|---|---|---|
| Insert at beginning | O(n) — needs the last node | O(1) |
| Insert at end | O(n) | O(1) |
| Insert after value | O(n) | O(1) |
| Delete by value | O(n) | O(1) |
| Traversal | O(n) | O(1) |

**Optimization:** keep a `tail` pointer instead of (or along with) `head`. Since `tail.next` is the head, both **insert at beginning and insert at end become O(1)**. This is how queues and round-robin schedulers are usually built.

---

## 7. Common Mistakes

1. **Using `while t != None`** → infinite loop. Always compare with `head`.
2. **Forgetting to re-close the circle** (`last.next = ...`) after inserting or deleting at the head.
3. **Not handling the single-node case** — `head.next is head`, so deleting it means `head = None`.
4. **Using `while cur is not head` for printing** — the loop never runs the first time if you start with `cur = head`. Use the `while True` + `break` pattern.
5. **Forgetting the empty list** — `head is None`, so any `head.next` crashes.
6. **Wrong "not found" detection** — in a circular list, "not found" means you came back to `head`, not that you reached `None`.

---

## 8. Where is it Used?

- **Round-robin scheduling** (OS gives each process a turn, then loops)
- **Circular buffers / queues**
- **Music or image playlists that repeat**
- **Multiplayer games** (turn order that loops)
- **Josephus problem** (classic circle elimination)

---

## 9. Practice Problems

**Basic**
- Count the nodes in a circular list
- Search for a value
- Delete the last node
- Insert at a given position

**Intermediate**
- Check whether a given linked list is circular
- Split a circular list into two halves
- Implement a **Josephus problem** solver using the CLL
- Convert the CLL to use a `tail` pointer (O(1) insert at both ends)

**Challenge**
- Implement a **Circular Doubly Linked List**
- Detect a cycle and find where it starts (LeetCode 142 — Linked List Cycle II)
- Build a round-robin scheduler with time slices

---

## Quick Summary

- In a circular list, the last node points to `head` — no `None` anywhere.
- Loop conditions change: `cur is not head` instead of `cur != None`.
- Always keep the circle closed after any insertion or deletion at the head or the end.
- Next topic: **Stack and Queue** (a circular list is a good base for a queue).
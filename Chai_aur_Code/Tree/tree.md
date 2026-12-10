# Recursion in Python — Learning Notes

> **Topic:** Recursion, with the factorial example
> **Language:** Python 3
> **Related topics:** Stack (the call stack is a stack!), Linked Lists

---

## Table of Contents

1. [What is Recursion?](#1-what-is-recursion)
2. [The Two Parts of Every Recursive Function](#2-the-two-parts-of-every-recursive-function)
3. [Factorial Example](#3-factorial-example)
4. [How It Works: The Call Stack](#4-how-it-works-the-call-stack)
5. [Production-Quality Version](#5-production-quality-version)
6. [Recursion vs Iteration](#6-recursion-vs-iteration)
7. [Python's Recursion Limit](#7-pythons-recursion-limit)
8. [Complexity](#8-complexity)
9. [More Examples of the Same Pattern](#9-more-examples-of-the-same-pattern)
10. [When a Naive Recursion is Slow: Fibonacci](#10-when-a-naive-recursion-is-slow-fibonacci)
11. [Why Learn Recursion Before Trees?](#11-why-learn-recursion-before-trees)
12. [Common Mistakes](#12-common-mistakes)
13. [How to Think Recursively (Checklist)](#13-how-to-think-recursively-checklist)
14. [Practice Problems](#14-practice-problems)

---

## 1. What is Recursion?

**Recursion** is when a function **calls itself** to solve a smaller version of the same problem.

Real-life picture: Russian nesting dolls. To find the smallest doll, open the doll, and repeat the same action on the doll inside, until you reach one that does not open.

```
Problem(n)  →  does a little work  +  Problem(n-1)
                                        └── same problem, smaller input
```

---

## 2. The Two Parts of Every Recursive Function

| Part | Meaning | If missing |
|---|---|---|
| **Base case** | The simplest input, answered **directly**, no further calls | Infinite recursion → `RecursionError` |
| **Recursive case** | Reduces the problem and calls the function itself on the smaller input | Not recursion at all |

**Rule:** every recursive call must move **closer to the base case** (here: `n` gets smaller each time).

---

## 3. Factorial Example

The factorial of `n` is the product of all positive integers up to `n`:

```
5! = 5 × 4 × 3 × 2 × 1 = 120
```

Notice that `5! = 5 × 4!`, and `4! = 4 × 3!`, and so on. So:

```
n! = n × (n-1)!        (recursive case)
0! = 1                 (base case)
```

```python
def factorial(n):
    if n == 0:                      # base case
        return 1
    return n * factorial(n - 1)     # recursive case

print(factorial(5))   # 120
print(factorial(0))   # 1
```

---

## 4. How It Works: The Call Stack

Each function call is placed on the **call stack** (the same LIFO stack you learned earlier). A call can only finish when the call it made has returned.

Running `factorial(3)` with a trace (this output is from `factorial_trace()` in the code file):

```
factorial(3) called
    factorial(2) called
        factorial(1) called
            factorial(0) called
            base case -> returns 1
        factorial(1) returns 1 * factorial(0) = 1
    factorial(2) returns 2 * factorial(1) = 2
factorial(3) returns 3 * factorial(2) = 6
```

### Two phases

```
Phase 1: GOING DOWN (calls are pushed on the stack)

   │ factorial(0) │  ← top, base case reached
   │ factorial(1) │
   │ factorial(2) │
   │ factorial(3) │  ← bottom

Phase 2: COMING BACK (calls return and are popped, multiplying)

   factorial(0) = 1
   factorial(1) = 1 × 1 = 1
   factorial(2) = 2 × 1 = 2
   factorial(3) = 3 × 2 = 6
```

The multiplication `n * ...` happens **on the way back**, after the inner call returns. That is why every pending call must stay on the stack until the base case is reached.

---

## 5. Production-Quality Version

The basic version has two problems:

- `factorial(-1)` never reaches `0`, so it recurses until Python stops it with `RecursionError`.
- `factorial(2.5)` has the same problem (2.5 → 1.5 → 0.5 → -0.5 …).

Validate the input first:

```python
def factorial(n):
    """Recursive factorial: n! = n * (n-1)!, with 0! = 1."""
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n must be an integer.")
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n == 0:                      # base case
        return 1
    return n * factorial(n - 1)     # recursive case
```

Tested:

| Input | Result |
|---|---|
| `factorial(5)` | `120` |
| `factorial(0)` | `1` |
| `factorial(-1)` | `ValueError` |
| `factorial(2.5)`, `factorial("5")` | `TypeError` |
| `factorial(True)` | `TypeError` (a `bool` is technically an `int` in Python, so we exclude it explicitly) |
| `n` from 0 to 199 | identical to `math.factorial(n)` |

(Validation runs on every recursive call here, which is a small cost. For a larger project, validate once in an outer function and keep the recursion in an inner helper.)

---

## 6. Recursion vs Iteration

```python
def factorial_iterative(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
```

| | Recursive | Iterative (loop) |
|---|---|---|
| Readability | Matches the math definition | Simple, but less "natural" for tree-like problems |
| Memory | **O(n)**, one stack frame per call | **O(1)** |
| Speed in Python | Slower (function call overhead) | Faster |
| Depth limit | Yes (about 1000 in Python) | No |

My measurement: 2,000 runs of `n = 500` took ~0.27 s recursively vs ~0.12 s with the loop. The iterative version is about twice as fast here.

**So why learn recursion?** For factorial, a loop is actually the better choice in Python. Recursion becomes the natural tool for problems with **self-similar structure**: trees, graphs, linked lists, divide-and-conquer (merge sort, quick sort), backtracking, and so on.

---

## 7. Python's Recursion Limit

Python limits the call depth to protect against stack overflow:

```python
import sys
print(sys.getrecursionlimit())   # 1000
```

My test results for `factorial(n)`:

| `n` | Result |
|---|---|
| 500, 900, 990 | works |
| 998 | works |
| 999 and above | `RecursionError: maximum recursion depth exceeded` |

The exact edge depends on how deep the code is already nested when you call the function, so treat **about 1000** as the practical limit. The iterative version handled `3000!` without a problem.

You can raise the limit with `sys.setrecursionlimit(...)`, but that is risky. Too high a value can crash the Python process (a real stack overflow). Prefer an **iterative version** for deep inputs.

**Also remember:** Python does **not** optimize tail recursion. Even a "tail-recursive" version still uses one stack frame per call.

---

## 8. Complexity

| | Time | Space |
|---|---|---|
| Recursive factorial | **O(n)**, n calls, one multiplication each | **O(n)** call stack |
| Iterative factorial | O(n) | **O(1)** |

(Strictly speaking, the multiplications work on very large integers once `n` grows, so the real cost is higher than O(n) for big `n`. For learning, O(n) multiplications is the standard answer.)

---

## 9. More Examples of the Same Pattern

All of these were run and checked.

```python
def sum_of_digits(n):
    n = abs(n)
    if n < 10:                      # base case: single digit
        return n
    return n % 10 + sum_of_digits(n // 10)

sum_of_digits(1234)    # 10


def power(base, exp):
    if exp == 0:                    # base case
        return 1
    return base * power(base, exp - 1)

power(2, 10)           # 1024


def reverse_string(s):
    if len(s) <= 1:                 # base case
        return s
    return reverse_string(s[1:]) + s[0]

reverse_string("hello")   # "olleh"
```

Each follows the same recipe: **base case** + **do a little work** + **call yourself on a smaller input**.

### Connection to Linked Lists

A linked list is itself recursive: a list is *a node followed by a smaller list*. So you can print one like this:

```python
def print_list(node):
    if node is None:            # base case: empty list
        return
    print(node.data)
    print_list(node.next)       # recursive case: the rest of the list
```

---

## 10. When a Naive Recursion is Slow: Fibonacci

```python
def fib_slow(n):
    if n <= 1:
        return n
    return fib_slow(n - 1) + fib_slow(n - 2)
```

Factorial makes **one** recursive call per level (a straight line). Fibonacci makes **two**, and the same subproblems are solved again and again:

```
                fib(4)
              /        \
          fib(3)       fib(2)
         /     \       /    \
     fib(2)  fib(1) fib(1) fib(0)
     /    \
 fib(1) fib(0)         ← fib(2) is computed twice, fib(1) three times
```

Measured: `fib_slow(20)` makes **21,891 calls** to produce one number. The cost is roughly **O(2ⁿ)**.

**Fix: memoization** (remember the answers already computed):

```python
def fib(n, memo=None):
    if memo is None:
        memo = {}
    if n <= 1:
        return n
    if n not in memo:
        memo[n] = fib(n - 1, memo) + fib(n - 2, memo)
    return memo[n]

fib(30)    # 832040
fib(90)    # 2880067194370816120
```

Now every `fib(k)` is computed only once → **O(n)** time. (Python also offers `functools.lru_cache` for this.) This idea is the doorway to **Dynamic Programming**.

---

## 11. Why Learn Recursion Before Trees?

Recursion comes right before **Trees** in the usual DSA order, and that is not an accident.

### Reason 1: A tree is a recursive structure

A linked list is "a node followed by a smaller list". A tree is "a node with a **left subtree** and a **right subtree**", and each subtree is itself a complete tree.

```
        1                     Tree rooted at 1
      /   \                   = node 1 + (tree rooted at 2) + (tree rooted at 3)
     2     3                  Tree rooted at 2
    / \     \                  = node 2 + (tree rooted at 4) + (tree rooted at 5)
   4   5     6                A node with no children = node + two EMPTY trees
```

Because every subtree has the same shape as the whole tree, **one function that handles "a node and its two subtrees" works at every level**. That is exactly what recursion does.

### Reason 2: The recursion template carries over directly

| Factorial | Tree |
|---|---|
| Base case: `n == 0` | Base case: `node is None` (empty tree) |
| Smaller problem: `n - 1` | Smaller problems: `node.left` and `node.right` |
| Combine: `n * factorial(n - 1)` | Combine: e.g. `1 + height(left) + ...` |

```python
class TreeNode:
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right


def height(node):
    if node is None:                    # base case: empty tree
        return 0
    return 1 + max(height(node.left), height(node.right))


def count_nodes(node):
    if node is None:
        return 0
    return 1 + count_nodes(node.left) + count_nodes(node.right)


def tree_sum(node):
    if node is None:
        return 0
    return node.data + tree_sum(node.left) + tree_sum(node.right)


def contains(node, target):
    if node is None:
        return False
    if node.data == target:
        return True
    return contains(node.left, target) or contains(node.right, target)
```

Each function is **3 to 5 lines**. For the tree above (nodes 1 to 6) the results are: height `3`, count `6`, sum `21`, `contains(root, 5)` is `True`, `contains(root, 9)` is `False`. An empty tree (`None`) gives `0`, `0`, `False` without any special code.

### Reason 3: Tree traversals are the "two phases" idea

In factorial, you saw that work can happen **on the way down** or **on the way back**. The three classic traversals are just different positions of the work relative to the two recursive calls:

```python
def preorder(node, out):
    if node is None:
        return
    out.append(node.data)          # work BEFORE the calls
    preorder(node.left, out)
    preorder(node.right, out)


def inorder(node, out):
    if node is None:
        return
    inorder(node.left, out)
    out.append(node.data)          # work BETWEEN the calls
    inorder(node.right, out)


def postorder(node, out):
    if node is None:
        return
    postorder(node.left, out)
    postorder(node.right, out)
    out.append(node.data)          # work AFTER the calls (like n * ... in factorial)
```

For the same tree:

| Traversal | Output |
|---|---|
| Preorder (node, left, right) | `[1, 2, 4, 5, 3, 6]` |
| Inorder (left, node, right) | `[4, 2, 5, 1, 3, 6]` |
| Postorder (left, right, node) | `[4, 5, 2, 6, 3, 1]` |

Same function skeleton, one line moved. If the "work after the call" idea from factorial is clear, this is easy.

### Reason 4: Trees need *branching* recursion

Factorial makes **one** call per level (a straight line, like a linked list). A tree needs **two** calls per node (left and right). You already saw this shape with Fibonacci in Section 10: its call diagram is itself a tree (`fib(4)` makes 9 calls in total, forming a binary tree of calls). Understanding how two recursive calls run one after another (the whole left side finishes before the right side starts) is a prerequisite for tree code.

### Reason 5: Without recursion you must manage the stack yourself

You can write traversals with loops, but then **you** have to maintain a stack by hand, exactly the Stack from your earlier lesson:

```python
def inorder_iterative(root):
    out, stack, cur = [], [], root
    while cur or stack:
        while cur:
            stack.append(cur)       # go as far left as possible
            cur = cur.left
        cur = stack.pop()
        out.append(cur.data)
        cur = cur.right
    return out
```

It gives the same output as the recursive `inorder` (verified), but it is much harder to read and to get right. The recursive version lets Python's **call stack** do this bookkeeping for you. Knowing both is useful, but the recursive way is how you *think* about trees first.

### Reason 6: Tree depth and Python's recursion limit

The call stack depth equals the **height of the tree**:

| Tree shape | Height | Recursive code |
|---|---|---|
| Balanced, 100,000 nodes | 17 | Fine |
| Skewed (a linked list in disguise), 2,000 nodes | 2,000 | `RecursionError` in Python (limit is about 1000) |

I tested both: `height()` works on a balanced 100,000-node tree, but fails on a 2,000-node skewed tree, while `inorder_iterative` handled the skewed tree. This is why **balanced trees** (AVL, Red-Black) matter, and why Section 7 on Python's limit is important.

All the tree code above is saved in `tree_preview.py`.

### Where else recursion is needed after Trees

| Topic | How recursion is used |
|---|---|
| Binary Search Tree (insert, search, delete) | Go left or right, recursively |
| Graph DFS | Visit a neighbour, recurse; same as preorder |
| Merge Sort, Quick Sort | Split the array, solve both halves, combine |
| Backtracking (N-Queens, Sudoku, subsets) | Try a choice, recurse, undo the choice |
| Dynamic Programming | Recursion + memoization (Section 10) |

### Summary: the learning chain

```
Linked List  →  Stack  →  Recursion  →  Trees  →  Graphs / Sorting / DP
 (nodes &       (LIFO,     (calls use    (recursive   (all build on the
  pointers)     call        the stack,    structure,    same recursion
                stack)      base case)    2 branches)   pattern)
```

Linked lists gave you **nodes and pointers**, the stack gave you **how calls are stored**, recursion gave you **how to solve self-similar problems**, and trees combine all three.

---

## 12. Common Mistakes

1. **Missing base case** → infinite recursion → `RecursionError`. Tested: a function with no base case fails with `maximum recursion depth exceeded`.
2. **Base case never reached** → e.g. `factorial(-1)` or `factorial(2.5)`; the argument never hits `0`.
3. **Not making the problem smaller** → calling `factorial(n)` instead of `factorial(n - 1)`.
4. **Forgetting `return`** on the recursive call → the function returns `None`:
   ```python
   def factorial(n):
       if n == 0:
           return 1
       n * factorial(n - 1)      # ❌ result thrown away → None
   ```
5. **Using recursion for very deep inputs** in Python → hits the limit around 1000.
6. **Overlapping subproblems** (Fibonacci) without memoization → exponential time.
7. **Confusing the two phases:** the work after the recursive call (`n * ...`) runs on the way **back**, not on the way down.

---

## 13. How to Think Recursively (Checklist)

1. **What is the smallest input I can answer directly?** → base case
2. **If I had the answer for a smaller input, how would I build the answer for this one?** → recursive case
3. **Does every call move closer to the base case?** → guarantees termination
4. **Trust the function.** Assume `factorial(n - 1)` already works and just use its result. Don't trace every level in your head.
5. **Check the depth and the repeated work:** could it exceed ~1000? Does it solve the same subproblem many times?

---

## 14. Practice Problems

**Basic**
- Sum of the first `n` natural numbers
- Count the digits of a number
- Print numbers from `n` down to 1 (and then 1 up to `n`; notice the position of the `print` before/after the call)
- Check whether a string is a palindrome recursively
- Find the length of a list/string without `len()`

**Intermediate**
- Greatest Common Divisor (Euclid's algorithm)
- Binary search (recursive version)
- Print / reverse a linked list recursively
- Generate all subsets of a list
- Tower of Hanoi
- Height, node count and sum of a binary tree (from Section 11), then the maximum value in a tree

**LeetCode**
- 509 — Fibonacci Number
- 70 — Climbing Stairs
- 50 — Pow(x, n)
- 206 — Reverse Linked List (recursive solution)
- 21 — Merge Two Sorted Lists (recursive solution)
- 344 — Reverse String

---

## Quick Summary

- Recursion = a function solving a problem by calling itself on a **smaller** input.
- Every recursive function needs a **base case** and a **recursive case** that moves toward it.
- Each call sits on the **call stack**: going down pushes calls, coming back pops them and combines the results.
- Factorial: `n! = n × (n-1)!`, `0! = 1`. Time O(n), space O(n) for the stack.
- Python's limit is about 1000 deep; loops are faster and safer for simple cases like factorial.
- Recursion shines on trees, linked lists, divide-and-conquer and backtracking; use **memoization** when subproblems repeat.
- Recursion comes **before Trees** because a tree is a recursive structure: a node plus two smaller trees, with `node is None` as the base case. Traversals are just the same function with the work placed before, between or after the two calls.
- Next topic: **Trees**, then **Binary Search**, **Sorting (merge sort)**.


# ---------------------------------------------------------------------------------------------------------------------------

# Introduction to Trees — Types and Representation

> **Topic:** Introduction to Tree, Types of Trees, Representation of Trees
> **Language:** Python 3
> **Builds on:** Linked Lists (nodes and pointers), Stack/Queue (traversals later), Recursion (trees are recursive)
> **Code file:** `tree_basics.py` (all code below was run and checked)

---

## Table of Contents

1. [What is a Tree?](#1-what-is-a-tree)
2. [Why Trees? (Linear vs Non-linear)](#2-why-trees-linear-vs-non-linear)
3. [Terminology](#3-terminology)
4. [Properties of Trees](#4-properties-of-trees)
5. [Types of Trees](#5-types-of-trees)
6. [Types of Binary Trees (by shape)](#6-types-of-binary-trees-by-shape)
7. [Special-Purpose Trees (a preview)](#7-special-purpose-trees-a-preview)
8. [Representation of Trees](#8-representation-of-trees)
9. [Comparing the Representations](#9-comparing-the-representations)
10. [Common Mistakes](#10-common-mistakes)
11. [Practice Problems](#11-practice-problems)

---

## 1. What is a Tree?

A **tree** is a **non-linear, hierarchical** data structure made of **nodes** connected by **edges**. It has one special starting node called the **root**, and every other node has **exactly one parent**.

```
                 A   ← root
              /  |  \
             B   C   D
            / \       \
           E   F       G   ← leaves: E, F, C, G
```

Formally, a tree is a **connected graph with no cycles**. This gives two useful facts:

- A tree with **n nodes** has exactly **n − 1 edges**.
- There is exactly **one path** between any two nodes.

A linked list is a special case: every node has one child at most. A tree lets a node have **many** children.

---

## 2. Why Trees? (Linear vs Non-linear)

| Linear (one after another) | Non-linear (branching) |
|---|---|
| Array, Linked List, Stack, Queue, Deque | **Tree**, Graph |

Trees model data that is naturally **hierarchical**:

| Where | What the tree is |
|---|---|
| File system | Folders contain files and folders |
| HTML page (DOM) | `<html>` → `<body>` → `<div>` … |
| Company chart | CEO → managers → employees |
| Databases | B-trees as indexes |
| Priority queue | Heap |
| Autocomplete | Trie |
| Compression | Huffman tree |
| Compilers / calculators | Expression tree |
| Machine learning | Decision tree |

**Speed idea (a preview of next topics):** searching a linked list is O(n), but a *balanced* search tree can search in **O(log n)**. With 1,000,000 items, that is about 20 steps instead of up to 1,000,000.

---

## 3. Terminology

Use this example tree (6 nodes) for all definitions:

```
        1
      /   \
     2     3
    / \     \
   4   5     6
```

| Term | Meaning | In the example |
|---|---|---|
| **Node** | One element of the tree | 1, 2, 3, 4, 5, 6 |
| **Edge** | Link between a parent and a child | 5 edges (always n − 1) |
| **Root** | Top node, has no parent | 1 |
| **Parent** | Node directly above | parent of 4 is 2 |
| **Child** | Node directly below | children of 2 are 4 and 5 |
| **Siblings** | Nodes with the same parent | 4 and 5 |
| **Leaf (external node)** | Node with no children | 4, 5, 6 |
| **Internal node** | Node with at least one child | 1, 2, 3 |
| **Degree of a node** | Number of children | degree(2) = 2, degree(3) = 1, degree(4) = 0 |
| **Degree of a tree** | Maximum degree of any node | 2 |
| **Path** | Sequence of nodes along edges | 1 → 2 → 5 |
| **Ancestors** | All nodes on the path from the root to a node (excluding itself) | ancestors of 5: 2, 1 |
| **Descendants** | All nodes below a node | descendants of 2: 4, 5 |
| **Subtree** | A node together with all its descendants | subtree of 3: {3, 6} |
| **Level** | Distance from the root (root is level 0) | 1 → 0; 2, 3 → 1; 4, 5, 6 → 2 |
| **Depth of a node** | Number of edges from the root to that node | depth(5) = 2 |
| **Height of a node** | Number of edges on the longest path down to a leaf | height(2) = 1, height(4) = 0 |
| **Height of a tree** | Height of the root | 2 (edges), which is 3 levels |

### Depth vs Height (the most confused pair)

```
Depth  → measured from the ROOT going DOWN to the node   (root has depth 0)
Height → measured from the node going DOWN to the deepest leaf (leaf has height 0)
```

### Careful: two conventions for "height"

| Convention | Single node | Empty tree | Example tree |
|---|---|---|---|
| **Edges** (most textbooks) | 0 | −1 | 2 |
| **Levels / nodes** (many coding problems) | 1 | 0 | 3 |

The `height()` function in the Recursion notes counted **levels** (empty = 0, single node = 1), so it returns 3 for this tree. In `tree_basics.py` both exist: `height()` (levels) and `height_edges()` = `height() − 1`. Always check which convention your book or exam uses.

---

## 4. Properties of Trees

For a **binary tree** (each node has at most 2 children), with the root at level 0 and height `h` measured in edges:

| Property | Formula |
|---|---|
| Edges in a tree with `n` nodes | `n − 1` |
| Maximum nodes at level `i` | `2^i` |
| Maximum nodes in a tree of height `h` | `2^(h+1) − 1` |
| Minimum nodes in a tree of height `h` | `h + 1` (a skewed tree) |
| Minimum height for `n` nodes | `⌊log₂ n⌋` |
| Maximum height for `n` nodes | `n − 1` (a skewed tree) |
| Leaves vs nodes with two children | `leaves = (nodes with 2 children) + 1` |

Check with the example tree: 3 leaves (4, 5, 6), 2 nodes with two children (1 and 2), and 3 = 2 + 1 ✓.

All of these formulas were verified by code on **2,000 random binary trees** (sizes 1 to 40), and the "max nodes per level" rule was checked on a perfect tree of height 3, which has `1, 2, 4, 8` nodes per level, total `15 = 2⁴ − 1`.

---

## 5. Types of Trees

### By number of children

| Type | Rule |
|---|---|
| **General tree (n-ary)** | Any node can have any number of children (folders, HTML) |
| **Binary tree** | Every node has **at most 2** children, called **left** and **right** |
| **Ternary tree** | At most 3 children |
| **k-ary tree** | At most k children |

The **binary tree** is the most important type in DSA. Almost everything in the coming topics (BST, heap, AVL, traversals) is built on it.

> A node in a binary tree has a *left* child and a *right* child, and they are different: a node with only a left child is not the same tree as a node with only a right child.

---

## 6. Types of Binary Trees (by shape)

All five shapes below were implemented as checker functions and tested.

### 6.1 Full (strict / proper) binary tree
Every node has **0 or 2** children (never exactly 1).
```
      1
     / \
    2   3
       / \
      4   5
```

### 6.2 Complete binary tree
All levels are completely filled **except possibly the last**, and the last level is filled **from left to right** with no gaps.
```
        1
      /   \
     2     3
    / \   /
   4   5 6        ← filled left to right
```
This is the shape used by **heaps** and the one that fits perfectly in an **array**.

### 6.3 Perfect binary tree
**All internal nodes have 2 children and all leaves are on the same level.** A perfect tree of height `h` has exactly `2^(h+1) − 1` nodes.
```
        1
      /   \
     2     3
    / \   / \
   4   5 6   7
```

### 6.4 Balanced binary tree (height-balanced)
For **every node**, the heights of its left and right subtrees differ by **at most 1**. This keeps the height close to `log n`, which makes search fast. (AVL trees enforce this rule.)

### 6.5 Degenerate / Skewed tree
Every node has **only one child**. It behaves like a linked list: height = `n − 1`, and operations become O(n).
```
  1               1
   \             /
    2           2
     \         /
      3       3
 right-skewed   left-skewed
```

### How the shapes relate (tested results)

| Example (level-order array) | full | complete | perfect | balanced | skewed |
|---|---|---|---|---|---|
| `[1,2,3,4,5,6,7]` | ✓ | ✓ | ✓ | ✓ | |
| `[1,2,3,None,None,4,5]` | ✓ | | | ✓ | |
| `[1,2,3,4,5,6]` | | ✓ | | ✓ | |
| `[1,2,3,None,4]` (gap on the left) | | **✗** | | ✓ | |
| `[1,2,3,4,None,None,None,5]` | | | | **✗** | |
| 1 → 2 → 3 → 4 (all right children) | | | | | ✓ |

Key relationships:
- **Perfect ⊂ Complete** and **Perfect ⊂ Full** (every perfect tree is both).
- **Full and complete are independent:** a tree can be one without the other (rows 2 and 3 above).
- A **perfect** tree is always balanced; a **skewed** tree with more than 2 nodes never is.

### A trap: "balanced" must hold at EVERY node

```
          1
        /   \
       2     5
      /     /
     3     6
    /
   4
```
At the root, the left height is 3 and the right is 2, so the difference is only 1. But at node 2, the left height is 2 and the right is 0, which breaks the rule. The tree is **not balanced** (my checker returns `False`). Checking only the root is a common mistake.

### Terminology warning
Books disagree on names. Some call a *perfect* tree "full", and some call a *full* tree "strict" or "proper". When in doubt, go by the **definition**, not the name.

---

## 7. Special-Purpose Trees (a preview)

These are all built on the binary tree, and they are coming up in later topics:

| Tree | Rule / purpose |
|---|---|
| **Binary Search Tree (BST)** | Left subtree < node < right subtree → fast search, insert, delete |
| **AVL tree** | A BST that rebalances itself (heights differ by ≤ 1) |
| **Red-Black tree** | A self-balancing BST with colour rules (used in many libraries) |
| **Heap (min / max)** | A *complete* binary tree where each parent is ≤ (or ≥) its children → priority queue |
| **B-tree / B+ tree** | Many keys per node, used in databases and file systems |
| **Trie** | One character per edge → prefix search, autocomplete |
| **Segment tree / Fenwick tree** | Range queries |
| **Expression tree** | Leaves are operands, internal nodes are operators |
| **Huffman tree** | Variable-length codes for compression |

**Important:** a binary tree is **not** automatically a BST. "Binary" only means "at most 2 children"; "search" adds an ordering rule.

---

## 8. Representation of Trees

### 8.1 Linked representation (most common)

Each node stores its data and references to its children, the same idea as a linked list node but with two links:

```python
class TreeNode:
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right
```

```
        [1]
       /   \
    [2]     [3]
    / \       \
  [4] [5]     [6]

  Node 2 = | left → 4 | data=2 | right → 5 |
  Node 3 = | left → None | data=3 | right → 6 |
```

Building the example tree:

```python
root = TreeNode(1,
        TreeNode(2, TreeNode(4), TreeNode(5)),
        TreeNode(3, None, TreeNode(6)))
```

- Uses memory only for nodes that exist.
- Easy to insert/delete nodes.
- Cannot jump to a node by index; you must walk from the root.
- Optional: add a `parent` pointer to a node to move upward.

---

### 8.2 Array representation (level order)

Store the nodes **level by level, left to right**, in an array. The tree structure is encoded in the **index arithmetic** (0-indexed):

```
left child  of index i  →  2i + 1
right child of index i  →  2i + 2
parent      of index i  →  (i − 1) // 2
```

```
        1
      /   \
     2     3
    / \     \
   4   5     6

index:   0   1   2   3   4   5   6
value: [ 1,  2,  3,  4,  5, None, 6 ]
```

Checks: children of index 1 (value 2) are at indexes 3 and 4 (values 4, 5) ✓. Parent of index 5 is `(5−1)//2 = 2` ✓. A `None` marks a missing node. Converting a linked tree to an array and back gave the identical tree on 500 random trees (up to 10 nodes) in my tests.

(If an exam uses **1-indexed** arrays: left = `2i`, right = `2i + 1`, parent = `i // 2`. Don't mix the two.)

```python
def left_index(i):   return 2 * i + 1
def right_index(i):  return 2 * i + 2
def parent_index(i): return (i - 1) // 2
```

**The big weakness: wasted space.** For a **complete** tree the array has no gaps, which is perfect. For a **skewed** tree, almost all slots are empty:

| Right-skewed tree with `n` nodes | Array slots needed |
|---|---|
| 3 | 7 |
| 5 | 31 |
| 10 | **1,023** |

In general, `2ⁿ − 1` slots for `n` nodes. That is why the array form is used for **complete trees (heaps)** and the linked form is used for general binary trees.

---

### 8.3 Representing a General Tree (any number of children)

A binary node has fixed `left`/`right` fields, so for a general tree (like A with children B, C, D) we need other approaches. Example used below:

```
        A
      / | \
     B  C  D
    / \     \
   E   F     G
```

**Option 1: Child list (adjacency list)**: each node maps to a list of its children.

```python
class GeneralTree:
    def __init__(self, root):
        self.root = root
        self.children = {root: []}

    def add_child(self, parent, child):
        self.children[parent].append(child)
        self.children[child] = []
```

Result:
```
{'A': ['B', 'C', 'D'], 'B': ['E', 'F'], 'C': [], 'D': ['G'], 'E': [], 'F': [], 'G': []}
```
Degree of `A` = 3 (just `len(children['A'])`); a node is a leaf if its list is empty. This is the form you will reuse for **graphs**.

**Option 2: Parent array / parent dictionary**: store each node's parent only.

```python
{'A': None, 'B': 'A', 'C': 'A', 'D': 'A', 'E': 'B', 'F': 'B', 'G': 'D'}
```
Very compact, and good for "go up to the root" questions. Finding the *children* of a node needs a scan.

**Option 3: First-Child / Next-Sibling (Left-Child Right-Sibling)**: converts **any tree into a binary tree**:

```
node.left  = its FIRST child
node.right = its NEXT SIBLING
```

For the tree above:
```
A
└─left→ B ─right→ C ─right→ D        (B, C, D are siblings, chained by right)
        │                    └─left→ G
        └─left→ E ─right→ F
```
Tested: the root `A` has `left = B`, `B.right = C`, and `A.right = None` (the root has no sibling). All 7 nodes are preserved. So a general tree needs only the 2-pointer `TreeNode` you already know.

---

## 9. Comparing the Representations

| | Linked (left/right) | Array (level order) | Child list (general tree) | Parent array |
|---|---|---|---|---|
| Works for | Binary trees | Mainly **complete** binary trees | Any tree | Any tree |
| Space | Only existing nodes + 2 pointers each | Wasteful if not complete (`2ⁿ − 1` worst case) | Compact | Very compact |
| Find parent | Needs a parent pointer | **O(1)**: `(i − 1) // 2` | Scan | **O(1)** |
| Find children | **O(1)** | **O(1)**: `2i + 1`, `2i + 2` | **O(1)** | Scan |
| Insert/delete flexibility | **Easy** | Hard (shifting, resizing) | Easy | Easy |
| Typical use | BST, expression tree | **Heap** | File systems, graphs | Union-Find |

---

## 10. Common Mistakes

1. **Confusing depth and height.** Depth counts down **from the root**, height counts down **to a leaf**.
2. **Mixing the height conventions** (edges vs levels). Check what the question expects: a single node has height 0 in one and 1 in the other.
3. **Level numbering:** root at level 0 (formulas above) or level 1 (some books). The formula `2^i` changes accordingly.
4. **Confusing full, complete and perfect.** Full = 0 or 2 children, complete = filled left to right, perfect = both and all leaves at the same level.
5. **Checking "balanced" only at the root.** It must hold at **every** node.
6. **Assuming a binary tree is a BST.** Binary means at most 2 children; BST also needs the ordering rule.
7. **Mixing 0-indexed and 1-indexed array formulas.**
8. **Using the array form for a skewed tree.** It needs `2ⁿ − 1` slots.
9. **Forgetting `None`** (the "empty tree") as the base case when you start writing recursive tree functions.

---

## 11. Practice Problems

**Basic**
- For the example tree, list the root, leaves, internal nodes, depth of every node, and the height of every node
- Draw a perfect binary tree of height 3 and count nodes per level
- Given an array `[10, 20, 30, 40, 50, 60, 70]`, draw the tree and find the parent and children of index 2
- Which of these is full? complete? perfect? (draw 4 small trees and classify them)
- Build the example tree with `TreeNode` objects

**Intermediate**
- Write `count_leaves`, `height` and `count_nodes` using recursion (see `tree_basics.py`)
- Write `is_full`, `is_perfect`, `is_complete` and `is_balanced`
- Convert a linked tree to an array and back (`to_array`, `from_array`)
- Convert a general tree into a binary tree with first-child/next-sibling
- Why does a skewed tree with 10 nodes need 1,023 array slots?

**LeetCode (after learning traversals)**
- 104 — Maximum Depth of Binary Tree
- 110 — Balanced Binary Tree
- 958 — Check Completeness of a Binary Tree
- 222 — Count Complete Tree Nodes
- 559 — Maximum Depth of N-ary Tree

---

## Quick Summary

- A **tree** is a hierarchical, non-linear structure: one root, every other node has exactly one parent, **n nodes = n − 1 edges**.
- Know the vocabulary: root, parent, child, sibling, leaf, internal node, degree, level, **depth** (from the root) and **height** (to a leaf).
- **Binary tree** = at most 2 children per node. Shapes: **full**, **complete**, **perfect**, **balanced**, **skewed**. Perfect ⊂ complete and perfect ⊂ full.
- Key formulas: max `2^i` nodes at level `i`, max `2^(h+1) − 1` nodes for height `h`, `leaves = (nodes with two children) + 1`.
- **Representations:** linked (`left`, `right` pointers), array (`2i+1`, `2i+2`, `(i−1)//2`, best for complete trees / heaps), and for general trees a child list, parent array, or first-child/next-sibling.
- Next topics: **tree traversals** (preorder, inorder, postorder with recursion, and level-order with a **queue**), then **Binary Search Trees**.
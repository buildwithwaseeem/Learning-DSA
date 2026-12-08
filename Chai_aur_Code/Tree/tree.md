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
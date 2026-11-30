## Array
# 🐍 Python `array` Module: Complete Study Notes & Reference

Python’s built-in `array` module provides a space-efficient way to store homogeneous data types (elements of the same type), similar to arrays in C. Unlike Python `list`s, arrays strictly enforce a single data type defined by a **typecode**.

---

## 1. Importing and Creating an Array

To use arrays, import the `array` module and initialize an array by passing a **typecode** and an iterable (such as a list).

### Common Typecodes

| Typecode | C Type | Python Type | Minimum Size (Bytes) |
| :--- | :--- | :--- | :--- |
| `'i'` | `signed int` | `int` | 2 (usually 4) |
| `'I'` | `unsigned int` | `int` | 2 (usually 4) |
| `'f'` | `float` | `float` | 4 |
| `'d'` | `double` | `float` | 8 |
| `'u'` | `wchar_t` | Unicode character | 2 |

### Initialization & Inspection

```python
from array import *

# Create a signed integer array
val = array('i', [1, 2, 3, 4, 5, 6])

# Check the typecode of the array
print(val.typecode)  # Output: i


## ------------------------------------------------------------------------------------------------------------------------------------
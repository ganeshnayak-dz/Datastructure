# Linked List

## Concepts

A **linked list** is a linear data structure where elements (nodes) are not stored in contiguous memory. Each node holds a value and a pointer/reference to the next node (and optionally the previous node).

### Why linked lists?

- **Dynamic size** — grow/shrink at runtime without reallocation.
- **Efficient insert/delete at head** — O(1) if you have a head pointer (no shifting).
- **No contiguous block needed** — nodes can live anywhere in memory.

### Trade-offs

- **No random access** — to reach the k-th element you must traverse from the head: O(k).
- **Extra memory** — each node stores one or two pointers in addition to the value.
- **Cache-unfriendly** — nodes may be scattered, so less cache-friendly than arrays.

---

## Types

| Type | Each node has | Traversal |
|------|----------------|-----------|
| **Singly** | `value`, `next` | One direction (head → tail) |
| **Doubly** | `value`, `next`, `prev` | Both directions |
| **Circular** | Same as above, but last node points to first | Loop from any node |

---

## Core operations (complexity)

| Operation | Singly | Doubly (with tail) |
|-----------|--------|---------------------|
| Access by index | O(n) | O(n) |
| Insert at head | O(1) | O(1) |
| Insert at tail | O(n)* | O(1) |
| Insert after known node | O(1) | O(1) |
| Delete head | O(1) | O(1) |
| Delete tail | O(n)* | O(1) |
| Search by value | O(n) | O(n) |

\* With a tail pointer, insert/delete at tail become O(1) for doubly linked list.

---

## What’s done (this repo)

### `basics/`

- **Singly linked list** (`singly_linked_list.py`)
  - Node (value, next)
  - Insert: at head, at tail, after, before, at index
  - Delete: at head, at tail, by value
  - Helpers: `is_empty`, `__len__`, `to_list`, `__repr__`

- **Doubly linked list** (`doubly_linked_list.py`)
  - Node (value, next, prev), head + tail
  - Insert: at head, at tail, after
  - Delete: at head, at tail
  - Helpers: same as above

### `algorithms/`

- Classic linked-list problems (see **plan.md** and the empty files there).
- Start coding in the corresponding `.py` file for each problem.

---

## Quick reference

- **Singly:** `basics/singly_linked_list.py`
- **Doubly:** `basics/doubly_linked_list.py`
- **Next steps:** `plan.md` and `algorithms/*.py`

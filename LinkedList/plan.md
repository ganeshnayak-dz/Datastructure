# Linked List — Practice Plan

Ordered list of problems to implement. Each has a matching empty file in `algorithms/` — open the file and start coding.

---

## 1. Traversal & search

| # | Problem | File |
|---|---------|------|
| 1 | Get node by index (0-based) | `algorithms/get_by_index.py` |
| 2 | Find / search by value (return node or index) | `algorithms/find_by_value.py` |

---

## 2. Two-pointer / classic

| # | Problem | File |
|---|---------|------|
| 3 | Reverse a linked list (iterative) | `algorithms/reverse_list.py` |
| 4 | Reverse a linked list (recursive) | `algorithms/reverse_list_recursive.py` |
| 5 | Middle of the list (slow/fast pointer) | `algorithms/middle_of_list.py` |
| 6 | Detect cycle (Floyd’s algorithm) | `algorithms/detect_cycle.py` |
| 7 | Remove Nth node from end (one pass) | `algorithms/remove_nth_from_end.py` |

---

## 3. Two lists

| # | Problem | File |
|---|---------|------|
| 8 | Merge two sorted linked lists | `algorithms/merge_two_sorted_lists.py` |
| 9 | Intersection of two linked lists (find merge node) | `algorithms/intersection_of_two_lists.py` |

---

## 4. Structure & other

| # | Problem | File |
|---|---------|------|
| 10 | Circular linked list (basic implementation) | `algorithms/circular_linked_list.py` |
| 11 | Check if linked list is palindrome | `algorithms/palindrome_check.py` |
| 12 | Sort linked list (e.g. merge sort) | `algorithms/sort_linked_list.py` |

---

## 5. Doubly — parity with singly (optional)

Add to `basics/doubly_linked_list.py` or separate file:

- `insert_before(target_value, value)`
- `insert_at_index(index, value)`
- `delete_value(value)`

---

## Suggested order

1. **get_by_index** → **find_by_value** (warm-up)
2. **reverse_list** (iterative) → **reverse_list_recursive**
3. **middle_of_list** → **detect_cycle** (same two-pointer idea)
4. **merge_two_sorted_lists**
5. **remove_nth_from_end**
6. **circular_linked_list**
7. **palindrome_check**, **intersection_of_two_lists**, **sort_linked_list**

Tick off in this file or in README as you complete each one.

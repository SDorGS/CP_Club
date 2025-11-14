
# Problem Analysis_Partitioning a Singly Linked List Around x

## Step 0: Definitions and Groundwork

### 0.1 Linked List

* **What it is:** A linked list is a **collection of nodes**, where each node contains:

  1. **Value (`val`)**: the data stored at that node.
  2. **Pointer (`next`)**: a reference to the **next node** in the list, or `None` if it is the last node.

* **Singly linked list:** Only **one pointer per node** (to the next node), unlike doubly linked lists, which also have a pointer to the previous node.

* **Why use a linked list:** It allows **dynamic memory allocation** (we don’t need to preallocate space for all elements) and **fast insertion or removal** at arbitrary positions without shifting other elements (unlike arrays/lists).

* **Notation:** We will call the start of the list `head`.

### 0.2 Problem Goal

We are given:

1. `head` → the first node of a singly linked list (or `None` if empty).
2. `x` → an integer pivot value.

We want:

* All nodes with `val < x` to appear **before** nodes with `val ≥ x`.
* **Relative order** within each partition **must be preserved**.

  * That is, if node `A` comes before node `B` in the original list, and both are `< x`, then `A` must still come before `B` in the new list.

### 0.3 Constraints

1. Number of nodes: 0 ≤ n ≤ 200
2. Node values: -100 ≤ val ≤ 100
3. Pivot: -200 ≤ x ≤ 200

> These constraints are important because they allow us to **reason about memory usage and pointer operations**. We won’t need to handle extremely large lists, but we still need an **O(1) extra space** solution to avoid memory issues.

## Step 1: Why Not Python Lists?

A first instinct might be:

* Convert the linked list to a Python list.
* Partition values `< x` and `≥ x` into separate Python lists.
* Rebuild the linked list by linking nodes according to the partitioned lists.

**Problems:**

1. **Memory cost:**

   * Each Python list stores **references to all nodes**, so we effectively double memory usage (`O(n)` extra).
   * On platforms with memory limits (like LeetCode), this may exceed limits.

2. **Redundant operations:**

   * We are storing references unnecessarily; linked lists **already have pointers connecting nodes**, so extra lists are not required.

**Conclusion:** We should operate **directly on the linked list** using **pointers only**, avoiding extra O(n) storage.

## Step 2: Conceptual Solution Using Two Sublists

Idea:

* As we traverse the original list node by node, we **build two sublists dynamically**:

1. `less_list` → nodes with `val < x`
2. `greater_equal_list` → nodes with `val ≥ x`

* At the end, we **link the last node of `less_list` to the first node of `greater_equal_list`**.

**Advantages:**

* **O(1) extra space:** We only need a few pointers.
* **Order preservation:** Nodes are appended to their sublist in the order they appear.

### Step 2.1 Dummy Nodes

**Why dummy nodes?**

* A dummy node is a node we create with a placeholder value (often 0) that **does not belong to the actual data**.
* Its purpose: simplifies **head assignment**.

**Problem without dummy:**

* If the first node belongs to the "greater_equal" partition, we would need a special case to assign the head.
* Dummy nodes allow uniform code: we always append to `curr.next` without worrying if the sublist is empty.

**Analogy:**

* Think of a dummy node as a **bookmark at the start of a partition**, marking the starting point. The actual content starts **after** this bookmark.

**Implementation:**

```python
less_dummy = ListNode(0)        # placeholder for "< x" sublist
greater_equal_dummy = ListNode(0)  # placeholder for ">= x" sublist

less_curr = less_dummy
greater_curr = greater_equal_dummy
```

* `less_curr` → pointer to the **last node** in `< x` sublist.
* `greater_curr` → pointer to the **last node** in `≥ x` sublist.

## Step 3: Traverse the Original List

We start at `curr = head` and iterate:

```python
while curr:
    next_node = curr.next  # Step 3.1
    curr.next = None       # Step 3.2

    if curr.val < x:       # Step 3.3
        less_curr.next = curr
        less_curr = curr
    else:
        greater_curr.next = curr
        greater_curr = curr

    curr = next_node       # Step 3.4
```

### Step 3.1 Save `next_node`

* **Why:** `curr.next` points to the next node.
* If we are about to move `curr` to a sublist, we must **detach it** first.
* Saving `next_node` ensures we **don’t lose the rest of the original list**.

### Step 3.2 Detach Node

* `curr.next = None`
* **Why:**

  * Prevents potential cycles.
  * Ensures each sublist is **cleanly separated**.
  * When we later link sublists, there are **no stray connections** from the original list.

### Step 3.3 Append to Correct Sublist

* If `curr.val < x`, append to `less_list`.

  * `less_curr.next = curr` → attach node to end of `< x` list.
  * `less_curr = curr` → move pointer to new last node.

* Else, append to `greater_equal_list`.

> Important: **Order preservation** is guaranteed because nodes are appended **in the order they appear**.

### Step 3.4 Move to Next Node

* `curr = next_node`
* Move pointer to the next node in the **original list**.

---

## Step 4: Combine the Sublists

After the loop:

```python
less_curr.next = greater_equal_dummy.next
```

* **Explanation:**

  * `less_curr` is the **last node of "< x" sublist**.
  * `greater_equal_dummy.next` is the **first real node** of the "≥ x" sublist.
  * We link them together.

```python
greater_curr.next = None
```

* **Why:**

  * Explicitly terminate the list.
  * Prevents accidental cycles if the last node in the "≥ x" sublist was originally connected to some node that is now excluded.

## Step 5: Return the Partitioned List

```python
return less_dummy.next
```

* Skip the dummy node to get the **actual head** of the new list.

## Step 6: Edge Cases

1. **Empty list (`head = None`)** → returns `None`.
2. **All nodes `< x`** → `greater_equal` sublist is empty; `less_list` returned.
3. **All nodes ≥ x** → `less_list` sublist is empty; dummy ensures head points correctly.
4. **Single node** → works naturally.

## Step 7: Complexity Analysis

* **Time Complexity:** `O(n)` → traverse all nodes once.
* **Space Complexity:** `O(1)` → only pointers, no extra storage.

> Meets constraints of tight-memory environments like LeetCode.

## Step 8: Visual Analogy

* Imagine a **line of students** with heights.
* You want **shorter students (< x) in front**.
* Walk down the line once, **assign each student to a front or back group**.
* At the end, **connect the two groups**, maintaining original order within each.

## Step 9: Python Implementation (Final, Annotated)

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def partition(head: ListNode, x: int) -> ListNode:
    # Step 1: Dummy nodes
    less_dummy = ListNode(0)
    greater_equal_dummy = ListNode(0)
    less_curr, greater_curr = less_dummy, greater_equal_dummy

    curr = head
    while curr:
        next_node = curr.next  # Save next pointer
        curr.next = None       # Detach node

        if curr.val < x:
            less_curr.next = curr
            less_curr = curr
        else:
            greater_curr.next = curr
            greater_curr = curr

        curr = next_node       # Move to next

    # Step 4: Combine sublists
    less_curr.next = greater_equal_dummy.next
    greater_curr.next = None  # Terminate

    return less_dummy.next
```

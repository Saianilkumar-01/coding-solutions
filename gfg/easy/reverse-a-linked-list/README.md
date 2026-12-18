# Reverse Linked List

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given the **head** of a singly linked list. Reverse the linked list and return the head of the reversed list.

 **Examples:** 

```
Input:

Output: 4 -> 3 -> 2 -> 1
Explanation: After reversing the linked list

``` ```
Input: 

Output: 8 -> 9 -> 10 -> 7 -> 2
Explanation: After reversing the linked list

``` ```
Input: 

Output: 8
Explanation:

```

## Solution

**Language:** Python  
**Runtime:** 0.8 s  
**Memory:** N/A  
**Submitted:** 2026-12-18T17:41:02.430Z  

```py
""" Structure of Linked List Node
class Node:
    def __init__(self, val):
        self.data = val
        self.next = None
"""

class Solution:
    def reverseList(self, head):
        # Code here
        
        prev = None
        curr = head
        
        
        while curr != None:
            
            nextnode = curr.next
            curr.next = prev
            prev = curr
            curr = nextnode
            
            
        return prev
        
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/reverse-a-linked-list/1)
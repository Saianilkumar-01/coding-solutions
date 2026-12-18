# Kth from End of Linked List

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given the **head** of a linked list and an integer **k**, return the kth node from the end of the linked list. If k is greater than the number of nodes in the list, return -1.

 **Examples :** 

```
Input: k = 2

Output: 8
Explanation: 

The 2nd node from end is 8.
``` ```
Input: k = 3

Output: 40

The 3rd node from the end is 40.
```
```
Input: k = 5

Output: -1
Explanation: The given linked list is 10 -> 5 -> 100 -> 5. Since 'k' is more than the number of nodes, the output is -1.

```

## Solution

**Language:** Python  
**Runtime:** 1.3 s  
**Memory:** N/A  
**Submitted:** 2026-12-18T17:34:46.792Z  

```py
""" Structure of Linked List Node
class Node:
    def __init__(self, x):
        self.data = x
        self.next = None
"""

class Solution:
    def getKthFromLast(self, head, k):
        # code here
        
        temp1 = head
        temp2 = head
        
        while k > 0:
            
            if temp2 == None:
                
                return -1
            
            temp2 = temp2.next
            k -= 1
            
        while temp2 != None:
            
            temp1 = temp1.next
            temp2 = temp2.next
            
        return temp1.data
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/nth-node-from-end-of-linked-list/1)
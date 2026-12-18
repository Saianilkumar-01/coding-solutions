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
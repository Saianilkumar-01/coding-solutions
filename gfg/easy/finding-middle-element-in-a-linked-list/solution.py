''' Linked List Node Structure
class node:
    def __init__(data):
        self.data = data
        self.next = None
'''

class Solution:
    def getMiddle(self, head):
        # code here
        
        temp1 = head
        temp2 = head
        
        while temp2 != None and temp2.next != None:
            
            temp1 = temp1.next
            temp2 = temp2.next.next
            
        return temp1.data

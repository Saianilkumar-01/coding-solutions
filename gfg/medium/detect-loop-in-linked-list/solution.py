''' Linked List Node Structure
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
'''

class Solution:
    def detectLoop(self, head):
        # code here
        
        temp = head
        stack = set()
        
        while temp != None:
            
            if temp not in stack:
                stack.add(temp)
            else:
                return True
            
            temp = temp.next
            
        return False
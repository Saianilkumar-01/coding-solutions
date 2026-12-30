# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        
        slow = head
        fast = head

        while fast.next:

            slow = slow.next
            if fast.next.next == None:
                return slow
            fast = fast.next.next
        
        return slow
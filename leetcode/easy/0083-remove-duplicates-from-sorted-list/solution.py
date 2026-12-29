# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:

        if not head:
            return None
        
        hashset = set()
        temp = head
        hashset.add(temp.val)
        while temp.next:

            if temp.next.val in hashset:
                temp.next = temp.next.next

            else:

                hashset.add(temp.next.val)
                temp = temp.next

        return head
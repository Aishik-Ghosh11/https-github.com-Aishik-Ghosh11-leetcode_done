# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if head is None or head.next is None:
            return head
        length = 1
        temp = head

        while temp.next:
            length += 1
            temp = temp.next
        
        k = k % length

        if k == 0:
            return head
        
        temp.next = head
        steps = length - k
        
        while steps > 0:
            temp = temp.next
            steps -= 1
        head = temp.next
        temp.next = None

        return head
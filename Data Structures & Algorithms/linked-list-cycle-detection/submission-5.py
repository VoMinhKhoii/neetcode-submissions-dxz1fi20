# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow , fast = head, head
        if not fast or not fast.next or not fast.next.next:
            return False

        while fast.next and fast.next.next:
            fast = fast.next.next
            slow = slow.next
            if not fast.next or not fast.next.next:
                return False
            if fast.val == slow.val:
                return True
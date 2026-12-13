# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        prev, curr, slow, = None, head, head
        len = 0
        count = 0 


        while slow:
            len += 1
            slow = slow.next
        
        to_remove_idx = len - n

        while curr is not None:
            if count == to_remove_idx:
                if to_remove_idx == 0:
                    head = head.next
                    return head
                prev.next = curr.next
                return head
            else:
                prev = curr
                curr = curr.next
                count += 1
        return head
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        
        stack = []
        slow_to_append = slow.next

        # cut in half
        slow.next = None
        while slow_to_append:
            stack.append(slow_to_append)
            slow_to_append = slow_to_append.next
        
        newHead = head
        curr = newHead

        while stack:
            top = stack.pop()
            if top == None:
                break
            top.next = curr.next
            curr.next = top
            curr = top.next
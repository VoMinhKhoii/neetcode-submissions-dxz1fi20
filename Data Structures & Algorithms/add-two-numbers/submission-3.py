# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy

        is_carry_one = False

        while l1 and l2:
            total = l1.val + l2.val
            if is_carry_one:
                total += 1
                is_carry_one = False
            
            if total >= 10:
                total = total % 10
                is_carry_one = True
            
            curr.next = ListNode(total)  # new node with just the digit
            curr = curr.next
            l1, l2 = l1.next, l2.next
        
        while l1: 
            total = l1.val
            if is_carry_one:
                total = total + 1
                is_carry_one = False
            if total >= 10:
                total = total % 10
                is_carry_one = True
            curr.next = ListNode(total)  # new node with just the digit
            curr = curr.next
            l1 = l1.next

        while l2: 
            total = l2.val
            if is_carry_one:
                total = total + 1
                is_carry_one = False
            if total >= 10:
                total = total % 10
                is_carry_one = True
            curr.next = ListNode(total)  # new node with just the digit
            curr = curr.next
            l2 = l2.next
        
        if is_carry_one:
            curr.next = ListNode(1)

        return dummy.next
            
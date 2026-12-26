# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head.next
        
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        # now slow is the midpoint
        second_head = slow.next
        slow.next = None
        
        curr = second_head
        tmp = None
        
        while curr:
            next_tmp = curr.next
            curr.next = tmp
            tmp = curr
            curr = next_tmp
        
        second_head = tmp

        while head and second_head:
            l1_tmp = head.next
            l2_tmp = second_head.next
            head.next = second_head
            second_head.next = l1_tmp
            head = l1_tmp
            second_head = l2_tmp
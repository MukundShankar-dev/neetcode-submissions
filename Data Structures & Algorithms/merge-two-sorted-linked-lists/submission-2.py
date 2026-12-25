# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        curr1 = list1
        curr2 = list2

        if list1 == None:
            return list2

        if list2 == None:
            return list1

        head= ListNode()
        curr = head

        while curr1 or curr2:
            if curr1 == None:
                curr.next = curr2
                return head.next
            
            if curr2 == None:
                curr.next = curr1
                return head.next
            
            if curr1.val <= curr2.val:
                curr.next = ListNode(curr1.val, None)
                curr1 = curr1.next
                curr = curr.next
                continue
            if curr2.val < curr1.val:
                curr.next = ListNode(curr2.val, None)
                curr2 = curr2.next
                curr = curr.next
                continue
        
        return head.next

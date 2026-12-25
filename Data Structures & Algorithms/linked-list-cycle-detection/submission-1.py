# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        seenNodes = set()
                
        while head != None:
            if head in seenNodes:
                return True
            else:
                seenNodes.add(head)
                head = head.next
        return False
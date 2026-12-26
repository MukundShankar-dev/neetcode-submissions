# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        stack = []
        tail = head
        
        while tail != None:
            stack.append(tail)
            tail = tail.next
        
        curr = head
        revElem = stack.pop()

        while curr:
            if curr == revElem:
                curr.next = None
                return
            if curr.next == revElem:
                curr.next.next = None
                return
            
            tmp = curr.next
            curr.next = revElem
            curr.next.next = tmp
            curr = curr.next.next
            revElem = stack.pop()
        return
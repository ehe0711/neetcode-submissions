# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        cur = head
        previous = None

        while cur:
            next_node = cur.next
            if previous == None:
                cur.next = None
            else:
                cur.next = previous
            
            previous = cur
            cur = next_node
        
        return previous

            

        

        
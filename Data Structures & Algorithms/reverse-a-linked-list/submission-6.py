# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        previous = None
        current = head

        if current is None:
            return None

        next_node = current.next
    

        while current is not None:
            current.next = previous
            previous = current
            current = next_node
            if next_node is not None:
                next_node = current.next
        
        return previous
            


            

        

        
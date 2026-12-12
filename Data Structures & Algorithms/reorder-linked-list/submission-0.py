# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # Find middle
        slow, fast = head, head

        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next # Ends up at middle once loop ends

        # Swap back half 
        back_previous = None
        back_half = slow.next
        slow.next = None
        
        while back_half is not None:
            next_node = back_half.next
            back_half.next = back_previous
            back_previous = back_half
            back_half = next_node

        # Add one from each end until complete
        dummy = ListNode()
        tail = dummy
        front_half = head
        while back_previous and front_half:
            tail.next = front_half
            tail = tail.next
            front_half = front_half.next
            tail.next = back_previous
            tail = tail.next
            back_previous = back_previous.next
        tail.next = back_previous or front_half

        return None

            

        
        

        
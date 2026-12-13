# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # Get length of linked list
        length = 0
        counter = head
        while counter != None:
            length += 1
            counter = counter.next
        
        target, target_tracker = length - n + 1, 0
        dummy = ListNode()
        tail = dummy
        
        while head != None:
            target_tracker += 1
            if target_tracker == target:
                tail.next = None
                head = head.next
                continue
            else:
                tail.next = head
            head = head.next
            tail = tail.next
        
        return dummy.next
        



        
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import heapq

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap = []

        for i in range(len(lists)):
            if not lists[i]:
                continue
            heap.append((lists[i].val, i, lists[i]))
        heapq.heapify(heap)
        
        dummy = ListNode()
        tail = dummy

        while heap:
            smallest = heapq.heappop(heap)
            val, list_num, node = smallest

            # Append to tail and update
            tail.next = node
            tail = tail.next

            # Put next value back into heap
            node = node.next
            if node is not None:
                heapq.heappush(heap, (node.val, list_num, node))
        
        return dummy.next


        

        
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import heapq


class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # Merge sort solution
        if not lists:
            return None
        return self.split(lists, 0, len(lists) - 1)

    def split(self, lists, left, right):
        if left > right:
            return None
        if left == right:
            return lists[left]
        
        middle = (left + right) // 2

        left_split = self.split(lists, left, middle)
        right_split = self.split(lists, middle + 1, right)

        return self.sort(left_split, right_split)

    def sort(self, left_split, right_split):
        dummy = ListNode()
        tail = dummy

        while left_split and right_split:
            if left_split.val < right_split.val:
                tail.next = left_split
                left_split = left_split.next
            else:
                tail.next = right_split
                right_split = right_split.next
            tail = tail.next

        tail.next = left_split or right_split

        return dummy.next

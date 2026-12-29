from collections import deque
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return

        queue = deque()
        curr = head.next

        while curr:
            nxt = curr.next
            curr.next = None
            queue.append(curr)
            curr = nxt

        track = head

        for i in range(len(queue)):
            if i % 2 == 0:
                track.next = queue.pop()
            else:
                track.next = queue.popleft()

            track = track.next
        track.next = None
            
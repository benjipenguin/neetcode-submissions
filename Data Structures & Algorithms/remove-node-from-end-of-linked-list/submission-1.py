# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        itr = head
        length = 0 
        while itr: 
            length += 1
            itr = itr.next

        target = length - n 

        if target == 0:
            return head.next

        itr = head #fixxxx the iter bhai because itr is stuck at the tail in the previous loop so it needs to re intialised.
        count = 0 

        while itr:
            if count == target - 1:
                itr.next = itr.next.next
                break
            itr = itr.next 
            count += 1

        return head
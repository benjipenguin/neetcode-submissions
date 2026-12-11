# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # 1. Calculate length
        itr = head
        length = 0 
        while itr: 
            length += 1
            itr = itr.next

        target = length - n 

        # 2. Edge case: Removing the head node
        if target == 0:
            return head.next

        # 3. Reset itr back to head for the second pass
        itr = head
        count = 0 

        while itr:
            if count == target - 1:
                itr.next = itr.next.next
                break
            itr = itr.next 
            count += 1

        return head
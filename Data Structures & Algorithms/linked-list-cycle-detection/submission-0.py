# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        hashset = set() #cannot contain duplicates 
        itr = head
        while itr:
            if itr in hashset: #checks with the entire node, not with itr.data
                return True
            hashset.add(itr)
            itr = itr.next
        return False
        
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        rev_list = None 
        itr = head
        while itr:
            node = ListNode(itr.val, rev_list)
            rev_list = node 
            itr = itr.next 

        return rev_list
        
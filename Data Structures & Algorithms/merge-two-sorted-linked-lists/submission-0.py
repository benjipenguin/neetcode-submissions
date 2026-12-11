# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        tail = dummy 
        while list1 and list2:
            if list1.val < list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next  #should go to next in tail, so that new values in tail can come
        #while loop terminates if any one of the list is empty, so we use if elif to attach any of the remaining elements to the tail

        if list1: #if list1 has elements left 
            tail.next = list1
        elif list2: #if list2 has elements left 
            tail.next = list2
        
        return dummy.next





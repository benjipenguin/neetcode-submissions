# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy 
        carry =  0 #initialise it to zero and update in the while loop 

        while l1 or l2 or carry:
            v1 = l1.val if l1 else 0  #loop runs even if the l1 is completed but if l2 isnt complete it will take 0 in place
            v2 = l2.val if l2 else 0 

            #summing up part
            sum = v1 + v2 + carry
            carry = sum // 10 #to take a carry value 
            sum %= 10 #to take the ones place digit if its a two digit sum
            curr.next = ListNode(sum)

            #updating the pointers 
            curr = curr.next
            l1 = l1.next if l1 else None
            #you can also  write it as:
            #if l1 is not None:
                #l1 = l1.next 
            l2 = l2.next if l2 else None

        return dummy.next
            

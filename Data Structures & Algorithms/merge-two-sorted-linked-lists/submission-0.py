# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(-101,None)
        cur = dummy

        h1,h2 = list1, list2

        while h1 and h2 :
            if(h1.val > h2.val):
                cur.next = h2
                h2 = h2.next

            else:
                cur.next = h1
                h1 = h1.next
        
            cur = cur.next

        if(h1 != None):
            cur.next = h1
        else:
            cur.next = h2

        return dummy.next 
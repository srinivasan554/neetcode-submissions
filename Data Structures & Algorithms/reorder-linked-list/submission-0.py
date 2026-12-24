# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        #find the middle and split it into two

        slow,fast = head,head

        while fast and fast.next :
            slow = slow.next
            fast = fast.next.next


        mid = slow

        head2 = mid.next

        mid.next = None

        #reverse the second half

        cur = head2
        prev = None

        while cur:
            temp = cur.next
            cur.next = prev
            prev = cur
            cur = temp
        
        head2 = prev

        #merge

        l1 = head
        l2 = head2

        while l1 and l2:
            temp1 = l1.next
            temp2 = l2.next
            l1.next = l2
            l2.next = temp1
            l1 = temp1
            l2 = temp2
        
        return

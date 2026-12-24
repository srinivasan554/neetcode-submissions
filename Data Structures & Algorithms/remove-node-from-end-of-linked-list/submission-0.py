# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        #create window
        dummy = ListNode(0,head)
        cur = dummy

        win_end = head 

        win_len = 0
        while win_len < n:
            cur = cur.next
            win_len = win_len + 1

        win_end = cur

        prev = dummy

        cur = dummy.next

        #move the window to last 

        while win_end.next:
            prev = cur
            cur = cur.next
            win_end = win_end.next

        # cur is the node need to be deleted

        prev.next = cur.next
        cur.next = None

        return dummy.next
        

        

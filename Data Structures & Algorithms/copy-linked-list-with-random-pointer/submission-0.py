"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        
        cur = head

        dummy = Node(0,None)

        mp = {None:None}

        cp = dummy

        while cur :

            #copy the forward way
            cp.next = Node(cur.val,None)

            #copy the memory address


            cp = cp.next

            mp[cur] = cp

            cur = cur.next

        cur = head

        cp = dummy.next

        while cur:

            #get the random address of curr and map it to the cp list address

            cp.random = mp[cur.random]
        
            cur = cur.next

            cp = cp.next

        return dummy.next

        

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        res = ListNode()
        n1 = 0
        n2 = 0
        power1 = 0
        power2 = 0
        node1 = l1
        node2 = l2
        while node1:
            n1 += node1.val * (10**power1)
            node1 = node1.next
            power1+= 1
        while node2:
            n2 += node2.val *(10**power2)
            node2 = node2.next
            power2+=1
        s = str(n1+n2)
        cur = res
        for num in s[::-1]:
            cur.next = ListNode(int(num))
            cur = cur.next
        return res.next
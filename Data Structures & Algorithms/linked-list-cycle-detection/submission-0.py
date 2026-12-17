# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        hash_map = {}
        node = head
        while node:
            address = node.next
            if address not in hash_map:
                hash_map[address] = node.next
                node=node.next
            else:
                return True

        return False

        
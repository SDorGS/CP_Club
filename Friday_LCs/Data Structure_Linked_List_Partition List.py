# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: Optional[ListNode], x: int) -> Optional[ListNode]:
        l = ListNode()
        l_head = l
        h_e = ListNode()
        h_e_head = h_e

        curr_l = l_head
        curr_h_e = h_e_head

        curr = head
        while curr != None:
            if curr.val < x:
                curr_l.next = curr
                curr_l = curr_l.next
            else:
                curr_h_e.next = curr
                curr_h_e = curr_h_e.next
            curr = curr.next
        curr_l.next = h_e_head.next
        curr_h_e.next = None
        return l.next

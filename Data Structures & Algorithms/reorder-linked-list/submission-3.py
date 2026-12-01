# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # find middle of list
        slow, fast = head, head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        # break connection
        second = slow.next
        slow.next = None

        # reverse right half
        prev, curr, tmp = None, second, second
        while curr:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp
        
        # merge lists
        while head and prev:
            tmp = head.next
            tmp2 = prev.next
            head.next = prev
            prev.next = tmp
            
            head = tmp
            prev = tmp2
        
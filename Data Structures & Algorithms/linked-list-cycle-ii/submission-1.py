# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return head
        
        follower, traverser = head, head

        while traverser:
            traverser = traverser.next
            if traverser:
                follower = follower.next
                traverser = traverser.next

            if follower == traverser:
                break
        
        if not traverser:
            return None
            
        _new = head

        while _new != traverser:
            _new = _new.next
            traverser = traverser.next
        
        return _new

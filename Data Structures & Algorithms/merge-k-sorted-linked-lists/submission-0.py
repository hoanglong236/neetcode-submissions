# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None
        arr = []
        for root in lists:
            while root:
                arr.append(root)
                root = root.next
        arr.sort(key=lambda x: x.val)
        dummy = ListNode()
        prev = dummy
        for node in arr:
            prev.next = node
            prev = node
        prev.next = None
        return dummy.next
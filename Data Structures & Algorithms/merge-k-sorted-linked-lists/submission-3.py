# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if len(lists) == 0:
            return None
        if len(lists) == 1:
            return lists[0]
        nodes = lists
        while len(nodes) > 1:
            n = len(nodes)
            tmp = []
            for i in range(n // 2):
                node1, node2 = nodes[2 * i], nodes[2 * i + 1]
                dummy = ListNode()
                node = dummy
                while node1 and node2:
                    if node1.val <= node2.val:
                        node.next = node1
                        node1 = node1.next
                    else:
                        node.next = node2
                        node2 = node2.next
                    node = node.next
                node.next = node1 if node1 else node2
                tmp.append(dummy.next)
            if n % 2 != 0:
                tmp.append(nodes[-1])
            nodes = tmp
        return nodes[0]
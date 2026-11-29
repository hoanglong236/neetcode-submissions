class Node:
    def __init__(self, key=0, val=0, prev=None, next=None):
        self.key = key
        self.val = val
        self.prev = prev
        self.next = next


class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head
        self.node_map = {}


    def _make_node_recently_used(self, node):
        prev, next = self.tail.prev, self.tail
        prev.next, next.prev = node, node
        node.prev, node.next = prev, next


    def _delete_least_recently_node(self):
        least_node = self.head.next
        self._delete_current_chain(least_node)
        del self.node_map[least_node.key]


    def _delete_current_chain(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev


    def get(self, key: int) -> int:
        if key not in self.node_map:
            return -1
        node = self.node_map[key]
        self._delete_current_chain(node)
        self._make_node_recently_used(node)
        return node.val


    def put(self, key: int, value: int) -> None:
        if key in self.node_map:
            node = self.node_map[key]
            self._delete_current_chain(node)
            node.val = value
        else:
            if self.capacity == 0:
                self._delete_least_recently_node()
            else:
                self.capacity -= 1
            node = Node(key, value)
            self.node_map[key] = node
        self._make_node_recently_used(node)
class TrieNode:

    def __init__(self):
        self.children = [None] * 26
        self.is_word = False


class PrefixTree:

    def __init__(self):
        self.root = TrieNode()


    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            o = ord(ch) - ord('a')
            if node.children[o] is None:
                node.children[o] = TrieNode()
            node = node.children[o]
        node.is_word = True


    def search(self, word: str) -> bool:
        node = self._get_last_node(word)
        return not node is None and node.is_word


    def startsWith(self, prefix: str) -> bool:
        node = self._get_last_node(prefix)
        return not node is None


    def _get_last_node(self, seq: str) -> TrieNode:
        node = self.root
        for ch in seq:
            o = ord(ch) - ord('a')
            if node.children[o] is None:
                return None
            node = node.children[o]
        return node
class TrieNode:

    def __init__(self):
        self.children = [False] * 26
        self.is_word = False


class PrefixTree:

    def __init__(self):
        self.root = TrieNode()


    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            o = ord(ch) - ord('a')
            if not node.children[o]:
                node.children[o] = TrieNode()
            node = node.children[o]
        node.is_word = True


    def search(self, word: str) -> bool:
        node = self.root
        for ch in word:
            o = ord(ch) - ord('a')
            if not node.children[o]:
                return False
            node = node.children[o]
        return node.is_word


    def startsWith(self, prefix: str) -> bool:
        node = self.root
        for ch in prefix:
            o = ord(ch) - ord('a')
            if not node.children[o]:
                return False
            node = node.children[o]
        return True
        
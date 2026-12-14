class TrieNode:

    def __init__(self, val=-1):
        self.current = val
        self.children = [False] * 26
        self.is_word = False


class PrefixTree:

    def __init__(self):
        self.root = TrieNode()


    def insert(self, word: str) -> None:
        node = self.root
        for i in range(len(word)):
            o = ord(word[i]) - ord('a')
            child = node.children[o]
            if child is False:
                child = TrieNode(o)
                node.children[o] = child
            node = child
        node.is_word = True


    def search(self, word: str) -> bool:
        node = self.root
        for ch in word:
            o = ord(ch) - ord('a')
            child = node.children[o]
            if child is False:
                return False
            node = child
        return node.is_word


    def startsWith(self, prefix: str) -> bool:
        node = self.root
        for ch in prefix:
            o = ord(ch) - ord('a')
            child = node.children[o]
            if child is False:
                return False
            node = child
        return True
        
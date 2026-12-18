class TrieNode:

    def __init__(self):
        self.children = [None] * 26
        self.is_word = False


class WordDictionary:

    def __init__(self):
        self.root = TrieNode()


    def addWord(self, word: str) -> None:
        node = self.root
        for ch in word:
            o = ord(ch) - ord('a')
            if node.children[o] is None:
                node.children[o] = TrieNode()
            node = node.children[o]
        node.is_word = True


    def search(self, word: str) -> bool:
        nodes = [self.root]
        for ch in word:
            if not nodes:
                return False
            tmp = []
            if ch == '.':
                for node in nodes:
                    for child in node.children:
                        if child is not None:
                            tmp.append(child)
            else:
                o = ord(ch) - ord('a')
                for node in nodes:
                    if node.children[o] is not None:
                        tmp.append(node.children[o])
            nodes = tmp

        for node in nodes:
            if node.is_word:
                return True
        return False


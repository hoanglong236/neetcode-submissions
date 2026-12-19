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
            child_idx = ord(ch) - ord('a')
            if node.children[child_idx] is None:
                node.children[child_idx] = TrieNode()
            node = node.children[child_idx]
        node.is_word = True


    def search(self, word: str) -> bool:
        return self._move_next_node(0, word, [self.root])


    def _move_next_node(self, idx, word, nodes):
        if idx == len(word):
            return any(node.is_word for node in nodes)

        next_nodes = []
        if word[idx] == '.':
            for node in nodes:
                for child in node.children:
                    if child is not None:
                        next_nodes.append(child)
        else:
            child_idx = ord(word[idx]) - ord('a')
            for node in nodes:
                if node.children[child_idx] is not None:
                    next_nodes.append(node.children[child_idx])

        if not next_nodes:
            return False
        return self._move_next_node(idx + 1, word, next_nodes)


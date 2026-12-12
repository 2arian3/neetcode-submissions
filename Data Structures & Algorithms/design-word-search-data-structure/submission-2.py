class TrieNode:
    def __init__(self):
        self.is_word = False
        self.childs: dict[str, TrieNode] = {}

class WordDictionary:

    def __init__(self):
        self.root_node = TrieNode()
        

    def addWord(self, word: str) -> None:
        curr = self.root_node
        for c in word:
            if c not in curr.childs:
                curr.childs[c] = TrieNode()
            curr = curr.childs[c]
        curr.is_word = True
        

    def search(self, word: str) -> bool:
        def _dfs(i: int, node: TrieNode) -> bool:
            curr = node

            for j in range(i, len(word)):
                c = word[j]
                if c == ".":
                    for child in curr.childs.values():
                        if _dfs(j + 1, child):
                            return True
                    return False
                if c not in curr.childs:
                    return False
                curr = curr.childs[c]
            
            return curr.is_word

        return _dfs(0, self.root_node)

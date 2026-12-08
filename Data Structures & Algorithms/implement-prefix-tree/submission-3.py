class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        self.isEnd = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        current = self.root

        for char in word:
            i = ord(char) - ord("a")
            if not current.children[i]:
                current.children[i] = TrieNode()
            current = current.children[i]
        current.isEnd = True

    def search(self, word: str) -> bool:
        current = self.root
        for char in word:
            i = ord(char) - ord("a")
            if not current.children[i]:
                return False
            current = current.children[i]
        return current.isEnd       

    def startsWith(self, prefix: str) -> bool:
        current = self.root
        for char in prefix:
            i = ord(char) - ord("a")
            if not current.children[i]:
                return False
            current = current.children[i]  
        return True
        
        
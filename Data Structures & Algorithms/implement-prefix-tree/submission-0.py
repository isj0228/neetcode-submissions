class TrieNode:
    def __init__(self):
        self.children = {}
        self.isEnd = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        current = self.root

        for i in range(len(word)):
            if word[i] not in current.children:
                current.children[word[i]] = TrieNode()
            current = current.children[word[i]]
            if i == (len(word) - 1):
                current.isEnd = True

    def search(self, word: str) -> bool:
        current = self.root
        for i in range(len(word)):
            if word[i] in current.children:
                current = current.children[word[i]]
                if i == (len(word) - 1) and current.isEnd:
                    return True            
        return False

    def startsWith(self, prefix: str) -> bool:
        current = self.root
        for i in range(len(prefix)):
            if prefix[i] not in current.children:
                return False
            else:
                current = current.children[prefix[i]]  
        return True
        
        
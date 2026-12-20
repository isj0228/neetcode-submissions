class WordDictionary:

    def __init__(self):
        self.children = {}
        self.isEnd = False

    def addWord(self, word: str) -> None:
        current = self

        for ch in word:
            index = ord(ch) - ord('a')
            if index not in current.children:
                current.children[index] = WordDictionary()
            current = current.children[index]
        current.isEnd = True

    def search(self, word: str) -> bool:
        def helper(current, index):
            if index == len(word):
                return current.isEnd

            if word[index] != '.':
                idx = ord(word[index]) - ord('a')
                if idx in current.children:
                    return helper(current.children[idx], index + 1)
                else:
                    return False

            for child in current.children.values():
                if child and helper(child, index + 1):
                    return True
            return False
        
        return helper(self, 0)
class WordDictionary:

    def __init__(self):
        self.children = [None] * 26
        self.isEnd = False

    def addWord(self, word: str) -> None:
        current = self

        for ch in word:
            index = ord(ch) - ord('a')
            if current.children[index] is None:
                current.children[index] = WordDictionary()
            current = current.children[index]
        current.isEnd = True

    def search(self, word: str) -> bool:
        def helper(current, index):
            if index == len(word):
                return current.isEnd

            if word[index] != '.':
                idx = ord(word[index]) - ord('a')
                if current.children[idx]:
                    return helper(current.children[idx], index + 1)
                else:
                    return False

            for child in current.children:
                if child and helper(child, index + 1):
                    return True
            return False
        
        return helper(self, 0)
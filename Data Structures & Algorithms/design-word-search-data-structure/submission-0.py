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
        def helper(current, word, index):
            if index == len(word):
                if current.isEnd:
                    return True
                else:
                    return False

            if word[index] != '.':
                idx = ord(word[index]) - ord('a')
                if current.children[idx]:
                    return helper(current.children[idx], word, index + 1)
                else:
                    return False

            for child in current.children:
                if child and helper(child, word, index + 1):
                    return True
            return False
        
        return helper(self, word, 0)
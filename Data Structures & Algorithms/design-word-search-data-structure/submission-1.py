class TrieNode:
    def __init__(self):
        self.children = {} # Dict of char to TrieNode
        self.is_end = False

class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root
        for ch in word:
            if ch not in curr.children:
                curr.children[ch] = TrieNode()
            curr = curr.children[ch]
        curr.is_end = True

    def search(self, word: str) -> bool:
        return self.searchHelper(self.root, word, 0)

    def searchHelper(self, node, word, idx):
        if idx >= len(word):
            return node.is_end
        
        ch = word[idx]
        if ch != '.':
            if ch not in node.children:
                return False
            return self.searchHelper(node.children[ch], word, idx + 1)
        else:
            for child in node.children:
                if self.searchHelper(node.children[child], word, idx + 1):
                    return True
        
        return False

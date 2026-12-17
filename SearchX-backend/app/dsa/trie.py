class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
        self.frequency = 0

class Trie:
    """Trie (prefix tree) used for query autocomplete."""
    def __init__(self):
        self.root = TrieNode()
        self._defaults = []

    def insert(self, word: str):
        word = word.strip().lower()
        if not word:
            return
        node = self.root
        for char in word:
            node = node.children.setdefault(char, TrieNode())
        node.is_end = True
        node.frequency += 1
        if word not in self._defaults:
            self._defaults.append(word)

    def search(self, prefix: str, limit: int = 6):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return []
            node = node.children[char]
        found = []
        self._collect(node, prefix, found)
        found.sort(key=lambda item: (-item[1], item[0]))
        return [word for word, _ in found[:limit]]

    def _collect(self, node, prefix, found):
        if node.is_end:
            found.append((prefix, node.frequency))
        for char, child in node.children.items():
            self._collect(child, prefix + char, found)

    def popular_defaults(self, limit=6):
        return self._defaults[:limit]

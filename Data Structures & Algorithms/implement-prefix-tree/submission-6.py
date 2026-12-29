class Node:
    def __init__(self, val=None):
        self.val = val
        self.children = {} # char -> Node
        self.is_word = False        

class PrefixTree:

    def __init__(self):
        self.root = Node()        

    def insert(self, word: str) -> None:
        node = self.root
        for char in word:
            if char in node.children:
                node = node.children[char]
            else:
                new_node = Node(char)
                node.children[char] = new_node
                node = new_node

        node.is_word = True

    def search(self, word: str) -> bool:
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            
            node = node.children[char]
        
        return node.is_word

    def startsWith(self, prefix: str) -> bool:
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            
            node = node.children[char]
        
        return True
        
class Dictionary:
    """
    Simple dictionary using a built-in word list and fallback.
    """
    
    def __init__(self):
        self.words = self._load_words()
    
    def _load_words(self):
        """
        Load word list from CSW24.txt (international Scrabble word list)
        """
        try:
            # Try to load from CSW24.txt
            with open('CSW24.txt', 'r') as f:
                words = set(word.strip().upper() for word in f 
                           if word.strip().isalpha() and 2 <= len(word.strip()) <= 15)
            print(f"Words loaded: {len(words)}")
            return words
        except FileNotFoundError:
            try:
                # Fallback to system dictionary
                with open('/usr/share/dict/words', 'r') as f:
                    words = set(word.strip().upper() for word in f 
                               if word.strip().isalpha() and 2 <= len(word.strip()) <= 15)
                print(f"Words loaded from system dictionary: {len(words)}")
                return words
            except FileNotFoundError:
                print("Error: No dictionary file found!")
                print("Please place CSW24.txt in the same directory.")
                import sys
                sys.exit(1)
    
    def is_valid_word(self, word):
        """Check if word is in dictionary"""
        return word.upper() in self.words
    
    def load_from_file(self, filename):
        """Load word list from file"""
        try:
            with open(filename, 'r') as f:
                self.words = set(word.strip().upper() for word in f 
                               if word.strip().isalpha() and 2 <= len(word.strip()) <= 15)
            return True
        except FileNotFoundError:
            return False
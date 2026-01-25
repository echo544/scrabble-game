import random

class TileBag:
    TILE_DISTRIBUTION = {
        'A': 9, 'B': 2, 'C': 2, 'D': 4, 'E': 12, 'F': 2, 'G': 3, 'H': 2,
        'I': 9, 'J': 1, 'K': 1, 'L': 4, 'M': 2, 'N': 6, 'O': 8, 'P': 2,
        'Q': 1, 'R': 6, 'S': 4, 'T': 6, 'U': 4, 'V': 2, 'W': 2, 'X': 1,
        'Y': 2, 'Z': 1, '*': 2  # * represents blank
    }
    
    TILE_VALUES = {
        'A': 1, 'B': 3, 'C': 3, 'D': 2, 'E': 1, 'F': 4, 'G': 2, 'H': 4,
        'I': 1, 'J': 8, 'K': 5, 'L': 1, 'M': 3, 'N': 1, 'O': 1, 'P': 3,
        'Q': 10, 'R': 1, 'S': 1, 'T': 1, 'U': 1, 'V': 4, 'W': 4, 'X': 8,
        'Y': 4, 'Z': 10, '*': 0
    }
    
    def __init__(self):
        self.bag = []
        for letter, count in self.TILE_DISTRIBUTION.items():
            self.bag.extend([letter] * count)
        random.shuffle(self.bag)
    
    def draw(self, n):
        """Draw n tiles from the bag"""
        drawn = []
        for _ in range(min(n, len(self.bag))):
            drawn.append(self.bag.pop())
        return drawn
    
    def return_tiles(self, tiles):
        """Return tiles to the bag"""
        self.bag.extend(tiles)
        random.shuffle(self.bag)
    
    def remaining(self):
        """Get number of tiles remaining"""
        return len(self.bag)
    
    @staticmethod
    def get_value(letter):
        """Get point value of a letter"""
        return TileBag.TILE_VALUES.get(letter.upper(), 0)


class Rack:
    def __init__(self):
        self.tiles = []
    
    def add_tiles(self, tiles):
        """Add tiles to rack"""
        self.tiles.extend(tiles)
    
    def remove_tiles(self, tiles):
        """Remove tiles from rack"""
        for t in tiles:
            if t in self.tiles:
                self.tiles.remove(t)
    
    def has_tiles(self, tiles):
        """Check if rack has specified tiles"""
        rack_copy = self.tiles.copy()
        for t in tiles:
            if t.upper() in rack_copy:
                rack_copy.remove(t.upper())
            elif '*' in rack_copy:  # can be any letter
                rack_copy.remove('*')
            else:
                return False
        return True
    
    def display(self):
        """Display rack contents"""
        return ' '.join(sorted(self.tiles))
    
    def size(self):
        """Get number of tiles in rack"""
        return len(self.tiles)
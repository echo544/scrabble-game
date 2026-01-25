from board import Board
from tiles import TileBag, Rack
from dictionary import Dictionary

class Game:
    def __init__(self):
        self.board = Board()
        self.bag = TileBag()
        self.rack = Rack()
        self.dictionary = Dictionary()
        self.score = 0
        self.move_history = []
        self.highest_score_word = ("", 0)
    
    def start(self):
        """Initialize game"""
        tiles = self.bag.draw(7)
        self.rack.add_tiles(tiles)
    
    def parse_position(self, pos):
        """Convert position like 'A4' to (row, col)"""
        if len(pos) < 2:
            return None
        col = ord(pos[0].upper()) - ord('A')
        try:
            row = int(pos[1:]) - 1
            if 0 <= row < 15 and 0 <= col < 15:
                return (row, col)
        except ValueError:
            pass
        return None
    
    def validate_move(self, word, row, col, direction):
        """Validate if move is legal"""
        word = word.upper()
        
        # Check word is in dictionary
        if not self.dictionary.is_valid_word(word):
            return False, "Word not in dictionary"
        
        # Check player has the tiles
        if not self._can_form_word(word, row, col, direction):
            return False, "You don't have the required tiles"
        
        # Check word fits on board
        if direction == 'right':
            if col + len(word) > 15:
                return False, "Word goes off the board"
        else:  # down
            if row + len(word) > 15:
                return False, "Word goes off the board"
        
        # Check first move covers center
        if self.board.is_empty():
            if not self._covers_center(row, col, direction, len(word)):
                return False, "First word must cover the center square (H8)"
        else:
            # Check word connects to existing tiles
            if not self._connects_to_board(word, row, col, direction):
                return False, "Word must connect to existing tiles"
        
        # Check for conflicts with existing tiles
        if not self._check_overlaps(word, row, col, direction):
            return False, "Word conflicts with existing tiles"
        
        # Validate any cross-words formed
        cross_words = self._get_cross_words(word, row, col, direction)
        for cw in cross_words:
            if not self.dictionary.is_valid_word(cw):
                return False, f"Invalid cross-word formed: {cw}"
        
        return True, "Valid move"
    
    def _can_form_word(self, word, row, col, direction):
        """Check if player can form word with their tiles and board tiles"""
        needed_tiles = []
        for i, letter in enumerate(word):
            if direction == 'right':
                existing = self.board.get_tile(row, col + i)
            else:
                existing = self.board.get_tile(row + i, col)
            
            if existing == ' ':
                needed_tiles.append(letter)
        
        return self.rack.has_tiles(needed_tiles)
    
    def _covers_center(self, row, col, direction, length):
        """Check if word covers center square (7, 7)"""
        if direction == 'right':
            return row == 7 and col <= 7 < col + length
        else:
            return col == 7 and row <= 7 < row + length
    
    def _connects_to_board(self, word, row, col, direction):
        """Check if word connects to existing tiles""" # if any position overlaps with existing tile
        for i in range(len(word)):
            if direction == 'right':
                if self.board.get_tile(row, col + i) != ' ':
                    return True
            else:
                if self.board.get_tile(row + i, col) != ' ':
                    return True
        
        # Check adjacency
        for i in range(len(word)):
            if direction == 'right':
                r, c = row, col + i
                # Above and below
                if r > 0 and self.board.get_tile(r - 1, c) != ' ':
                    return True
                if r < 14 and self.board.get_tile(r + 1, c) != ' ':
                    return True
            else:
                r, c = row + i, col
                # Left and right
                if c > 0 and self.board.get_tile(r, c - 1) != ' ':
                    return True
                if c < 14 and self.board.get_tile(r, c + 1) != ' ':
                    return True
        
        return False
    
    def _check_overlaps(self, word, row, col, direction):
        """Check if word matches existing tiles where they overlap"""
        for i, letter in enumerate(word):
            if direction == 'right':
                existing = self.board.get_tile(row, col + i)
            else:
                existing = self.board.get_tile(row + i, col)
            
            if existing != ' ' and existing != letter:
                return False
        return True
    
    def _get_cross_words(self, word, row, col, direction):
        """Get all cross-words formed by this move"""
        cross_words = []
        
        for i, letter in enumerate(word):
            if direction == 'right':
                r, c = row, col + i
                if self.board.get_tile(r, c) == ' ': # if placing new tile
                    # Check for vertical cross-word
                    cw = self._extract_cross_word(r, c, 'down')
                    if len(cw) > 1:
                        cross_words.append(cw)
            else: # down
                r, c = row + i, col
                if self.board.get_tile(r, c) == ' ':
                    # Check for horizontal cross-word
                    cw = self._extract_cross_word(r, c, 'right')
                    if len(cw) > 1:
                        cross_words.append(cw)
        
        return cross_words
    
    def _extract_cross_word(self, row, col, direction):
        """Extract cross-word at position"""
        letters = []
        
        if direction == 'right':
            # Find start
            c = col
            while c > 0 and self.board.get_tile(row, c - 1) != ' ':
                c -= 1
            # Collect letters
            while c < 15 and (self.board.get_tile(row, c) != ' ' or c == col):
                if c == col:
                    letters.append('?')  # placeholder for new tile
                else:
                    letters.append(self.board.get_tile(row, c))
                c += 1
        else:  # down
            # Find start
            r = row
            while r > 0 and self.board.get_tile(r - 1, col) != ' ':
                r -= 1
            # Collect letters
            while r < 15 and (self.board.get_tile(r, col) != ' ' or r == row):
                if r == row:
                    letters.append('?')  # placeholder for new tile
                else:
                    letters.append(self.board.get_tile(r, col))
                r += 1
        
        return ''.join(letters)
    
    def play_word(self, word, row, col, direction):
        """Place word on board and calculate score"""
        word = word.upper()
        tiles_used = []
        main_word_score = 0
        word_multiplier = 1
        
        # Place tiles and calculate main word score
        for i, letter in enumerate(word):
            if direction == 'right':
                r, c = row, col + i
            else:
                r, c = row + i, col
            
            existing = self.board.get_tile(r, c)
            if existing == ' ':
                # New tile placed
                self.board.place_tile(r, c, letter)
                tiles_used.append(letter)
                
                # Calculate letter score with premium
                letter_score = TileBag.get_value(letter)
                premium = self.board.get_premium(r, c)
                
                if premium == 'DL':
                    letter_score *= 2
                elif premium == 'TL':
                    letter_score *= 3
                elif premium == 'DW':
                    word_multiplier *= 2
                elif premium == 'TW':
                    word_multiplier *= 3
                
                main_word_score += letter_score
            else:
                # Existing tile
                main_word_score += TileBag.get_value(existing)
        
        main_word_score *= word_multiplier
        
        # Calculate cross-word scores
        cross_score = self._calculate_cross_scores(word, row, col, direction)
        
        total_score = main_word_score + cross_score
        
        # Bingo bonus
        if len(tiles_used) == 7:
            total_score += 50
        
        # Update game state
        self.score += total_score
        self.rack.remove_tiles(tiles_used)
        self.move_history.append({
            'word': word,
            'position': f"{chr(col + 65)}{row + 1}",
            'direction': direction,
            'score': total_score
        })
        
        if total_score > self.highest_score_word[1]:
            self.highest_score_word = (word, total_score)
        
        # Refill rack
        new_tiles = self.bag.draw(7 - self.rack.size())
        self.rack.add_tiles(new_tiles)
        
        return total_score
    
    def _calculate_cross_scores(self, word, row, col, direction):
        """Calculate scores for cross-words"""
        total = 0
        
        for i, letter in enumerate(word):
            if direction == 'right':
                r, c = row, col + i
            else:
                r, c = row + i, col
            
            if self.board.get_tile(r, c) == ' ': # this is a new tile, check for cross-word
                if direction == 'right':
                    cw_score = self._calculate_word_at(r, c, 'down', letter)
                else:
                    cw_score = self._calculate_word_at(r, c, 'right', letter)
                total += cw_score
        
        return total
    
    def _calculate_word_at(self, row, col, direction, new_letter):
        """Calculate score of word at position with new letter"""
        if direction == 'right':
            # Check if there are adjacent tiles
            if (col == 0 or self.board.get_tile(row, col - 1) == ' ') and \
               (col == 14 or self.board.get_tile(row, col + 1) == ' '):
                return 0
        else:
            if (row == 0 or self.board.get_tile(row - 1, col) == ' ') and \
               (row == 14 or self.board.get_tile(row + 1, col) == ' '):
                return 0
        
        score = 0
        word_mult = 1
        
        # Find start
        if direction == 'right':
            c = col
            while c > 0 and self.board.get_tile(row, c - 1) != ' ':
                c -= 1
            # Calculate score
            while c < 15 and (self.board.get_tile(row, c) != ' ' or c == col):
                if c == col:
                    letter_score = TileBag.get_value(new_letter)
                    premium = self.board.get_premium(row, c)
                    if premium == 'DL':
                        letter_score *= 2
                    elif premium == 'TL':
                        letter_score *= 3
                    elif premium == 'DW':
                        word_mult *= 2
                    elif premium == 'TW':
                        word_mult *= 3
                    score += letter_score
                else:
                    score += TileBag.get_value(self.board.get_tile(row, c))
                c += 1
        else:
            r = row
            while r > 0 and self.board.get_tile(r - 1, col) != ' ':
                r -= 1
            while r < 15 and (self.board.get_tile(r, col) != ' ' or r == row):
                if r == row:
                    letter_score = TileBag.get_value(new_letter)
                    premium = self.board.get_premium(r, col)
                    if premium == 'DL':
                        letter_score *= 2
                    elif premium == 'TL':
                        letter_score *= 3
                    elif premium == 'DW':
                        word_mult *= 2
                    elif premium == 'TW':
                        word_mult *= 3
                    score += letter_score
                else:
                    score += TileBag.get_value(self.board.get_tile(r, col))
                r += 1
        
        return score * word_mult
    
    def exchange_tiles(self, tiles_to_exchange):
        """Exchange tiles from rack"""
        tiles_to_exchange = [t.upper() for t in tiles_to_exchange]
        
        if self.bag.remaining() < len(tiles_to_exchange):
            return False, "Not enough tiles in bag to exchange"
        
        if not all(t in self.rack.tiles for t in tiles_to_exchange):
            return False, "You don't have those tiles"
        
        # Exchange
        self.rack.remove_tiles(tiles_to_exchange)
        new_tiles = self.bag.draw(len(tiles_to_exchange))
        self.rack.add_tiles(new_tiles)
        self.bag.return_tiles(tiles_to_exchange)
        
        return True, f"Exchanged {len(tiles_to_exchange)} tile(s)"
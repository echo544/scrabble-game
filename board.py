class Board:
    def __init__(self):
        self.grid = [[' ' for _ in range(15)] for _ in range(15)]
        self.premium = self._init_premium_squares()
        
    def _init_premium_squares(self):
        """Initialize premium square positions (simplified symmetric pattern)"""
        p = {}
        # Triple Word Score (TW) - corners and strategic positions
        tw = [(0,0), (0,7), (0,14), (7,0), (7,14), (14,0), (14,7), (14,14)]
        for pos in tw:
            p[pos] = 'TW'
        
        # Double Word Score (DW) - including center
        dw = [(1,1), (2,2), (3,3), (4,4), (7,7), (10,10), (11,11), (12,12), (13,13),
              (1,13), (2,12), (3,11), (4,10), (10,4), (11,3), (12,2), (13,1)]
        for pos in dw:
            p[pos] = 'DW'
        
        # Triple Letter Score (TL)
        tl = [(1,5), (1,9), (5,1), (5,5), (5,9), (5,13), (9,1), (9,5), (9,9), (9,13), (13,5), (13,9)]
        for pos in tl:
            p[pos] = 'TL'
        
        # Double Letter Score (DL)
        dl = [(0,3), (0,11), (2,6), (2,8), (3,0), (3,7), (3,14), (6,2), (6,6), (6,8), (6,12),
              (7,3), (7,11), (8,2), (8,6), (8,8), (8,12), (11,0), (11,7), (11,14), (12,6), (12,8), (14,3), (14,11)]
        for pos in dl:
            p[pos] = 'DL'
        
        return p
    
    def display(self):
        """Display the board in terminal"""
        # Column headers
        print("\n    ", end="")
        for c in "ABCDEFGHIJKLMNO":
            print(f" {c}  ", end="")
        print()
        
        print("   +" + "---+" * 15) # top border
        
        # Rows
        for i in range(15):
            # Row number
            print(f"{i+1:2} |", end="")
            
            # Cells
            for j in range(15):
                tile = self.grid[i][j]
                if tile != ' ':
                    # Tile placed
                    print(f" {tile} |", end="")
                else:
                    # Empty square (show premium or dot)
                    prem = self.premium.get((i, j), '')
                    if prem == 'TW':
                        print(" = |", end="")
                    elif prem == 'DW':
                        print(" + |", end="")
                    elif prem == 'TL':
                        print(" ^ |", end="")
                    elif prem == 'DL':
                        print(" - |", end="")
                    elif (i, j) == (7, 7):
                        print(" * |", end="")
                    else:
                        print(" . |", end="")
            
            # End of row
            print(f" {i+1}")
            
            print("   +" + "---+" * 15) # row separator
        
        # Column headers again at bottom
        print("    ", end="")
        for c in "ABCDEFGHIJKLMNO":
            print(f" {c}  ", end="")
        print("\n")
        
        # Legend
        print("\nPremium Squares:")
    print("  * = Center (Double Word Score)")
    print("  + = Double Word Score (DW) - Doubles the entire word score")
    print("  = = Triple Word Score (TW) - Triples the entire word score")
    print("  - = Double Letter Score (DL) - Doubles the letter's point value")
    print("  ^ = Triple Letter Score (TL) - Triples the letter's point value")
    print("  . = Normal square (no bonus)")
    
    def get_tile(self, row, col):
        """Get tile at position"""
        return self.grid[row][col]
    
    def place_tile(self, row, col, letter):
        """Place a tile on the board"""
        self.grid[row][col] = letter
    
    def is_empty(self):
        """Check if board is empty"""
        return all(self.grid[i][j] == ' ' for i in range(15) for j in range(15))
    
    def get_premium(self, row, col):
        """Get premium square type at position"""
        return self.premium.get((row, col), None)
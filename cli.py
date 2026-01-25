import sys
from game import Game

def clear_screen():
    """Clear terminal screen"""
    print("\n" * 2)

def display_game_state(game):
    """Display current game state"""
    clear_screen()
    print("=" * 60)
    print(f"Scrabble Score: {game.score}")
    print("=" * 60)
    game.board.display()
    print(f"\nYour tiles: [{game.rack.display()}]")
    print(f"Tiles in bag: {game.bag.remaining()}")
    print("=" * 60)

def get_word_input():
    """Get word from user"""
    word = input("\nEnter word (or 'q' to quit, 'x' to exchange tiles): ").strip().lower()
    return word

def get_position_input():
    """Get starting position"""
    pos = input("Enter starting position (e.g., h8): ").strip().lower()
    return pos

def get_direction_input():
    """Get word direction"""
    direction = input("Enter direction (right/down): ").strip().lower()
    while direction not in ['right', 'down']:
        print("Invalid direction. Please enter 'right' or 'down'.")
        direction = input("Enter direction (right/down): ").strip().lower()
    return direction

def exchange_tiles_flow(game):
    """Handle tile exchange"""
    print(f"\nYour tiles: [{game.rack.display()}]")
    tiles = input("Enter tiles to exchange (e.g., ABC or A B C): ").strip().replace(' ', '')
    
    if not tiles:
        print("No tiles selected.")
        return
    
    success, message = game.exchange_tiles(list(tiles))
    print(message)
    if success:
        input("\nPress Enter to continue")

def play_turn(game):
    """Execute one turn"""
    display_game_state(game)
    
    word = get_word_input()
    
    # Quit game
    if word == 'q':
        return False
    
    # Exchange tiles
    if word == 'x':
        exchange_tiles_flow(game)
        return True
    
    # Check if word is valid in dictionary first
    if not game.dictionary.is_valid_word(word.upper()):
        print(f"\nInvalid word: '{word}' is not in the dictionary")
        return True
    
    # Get position and direction
    pos = get_position_input()
    parsed_pos = game.parse_position(pos)
    
    if not parsed_pos:
        print(f"Invalid position: '{pos}'. Use format like 'h8'.")
        return True
    
    row, col = parsed_pos
    direction = get_direction_input()
    
    # Validate move: checking placement rules, connections, conflicts
    valid, message = game.validate_move(word, row, col, direction)
    
    if not valid:
        print(f"\nInvalid move: {message}")
        return True
    
    # Play the word
    score = game.play_word(word, row, col, direction)
    print(f"\n✓ '{word.upper()}' played for {score} points!")
    
    return True

def show_game_summary(game):
    """Display end game summary"""
    clear_screen()
    print("=" * 60)
    print("* * * Game Over * * *")
    print("=" * 60)
    print(f"\nFinal Score: {game.score}")
    print(f"Highest Scoring Word: {game.highest_score_word[0]} ({game.highest_score_word[1]} points)")
    print(f"\nMove History:")
    print("-" * 60)
    for i, move in enumerate(game.move_history, 1):
        print(f"{i}. {move['word']} at {move['position']} ({move['direction']}) - {move['score']} points")
    print("=" * 60)

def main():
    """Main game loop"""
    print("\n" + "=" * 60)
    print("* * * Scrabble * * *")
    print("=" * 60)
    print("\nRules:")
    print("- First word must cover the center square (h8)")
    print("- Words must connect to existing tiles")
    print("- Use 'q' to quit, 'x' to exchange tiles")
    print("\n" + "=" * 60)
    input("\nPress Enter to start the game")
    
    # Initialize game
    game = Game()
    game.start()
    
    # Main game loop
    continue_playing = True
    while continue_playing:
        continue_playing = play_turn(game)
        
        # Check if no tiles left
        if game.rack.size() == 0 and game.bag.remaining() == 0:
            print("\nAll tiles used!")
            continue_playing = False
    
    show_game_summary(game) # show

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nGame interrupted")
        sys.exit(0)
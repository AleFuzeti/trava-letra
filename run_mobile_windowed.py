import pygame
import os
from main import TravaLetraGame
from screens.menu_screen import MenuScreen
from screens.category_screen import CategoryScreen
from screens.setup_screen import SetupScreen
from screens.game_screen import GameScreen
from screens.result_screen import ResultScreen


def run_mobile_windowed(width=390, height=844):
    """Run game in a window sized like a mobile device (non-fullscreen).

    This script creates the main game instance, overrides the window
    size and display mode, rebuilds screens with the new size and runs.
    """
    # Ensure pygame is initialized
    pygame.init()

    game = TravaLetraGame()

    # Force windowed mobile resolution
    game.is_mobile = False
    game.WINDOW_WIDTH = width
    game.WINDOW_HEIGHT = height
    game.screen = pygame.display.set_mode((width, height))

    # Recreate screens with mobile size
    game.menu_screen = MenuScreen(width, height)
    game.category_screen = CategoryScreen(width, height)
    game.setup_screen = None
    game.game_screen = None
    game.result_screen = None

    # Start the game loop
    game.run()


if __name__ == "__main__":
    # Example sizes you can try: 360x800, 390x844, 412x915
    run_mobile_windowed(390, 844)

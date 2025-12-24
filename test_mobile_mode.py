"""
Script para testar o jogo em modo mobile (simulado no desktop)
"""
import pygame
import sys
import os

# Adicionar o diretório raiz ao path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from screens.menu_screen import MenuScreen
from screens.category_screen import CategoryScreen
from screens.setup_screen import SetupScreen
from screens.game_screen import GameScreen
from screens.result_screen import ResultScreen

class TravaLetraGameMobileTest:
    def __init__(self):
        pygame.init()
        
        # FORÇAR MODO MOBILE PARA TESTE
        self.is_mobile = True
        
        # Simular resolução mobile landscape (800x480)
        self.WINDOW_WIDTH = 800
        self.WINDOW_HEIGHT = 480
        self.screen = pygame.display.set_mode((self.WINDOW_WIDTH, self.WINDOW_HEIGHT))
        
        pygame.display.set_caption("Trava-Letra [TESTE MOBILE 800x480]")
        
        print("=" * 70)
        print("🧪 MODO DE TESTE MOBILE ATIVADO")
        print("=" * 70)
        print(f"   📱 Resolução: {self.WINDOW_WIDTH}x{self.WINDOW_HEIGHT} (landscape)")
        print(f"   🖱️  Use o mouse para simular touch")
        print(f"   ⌨️  ESC para voltar/sair")
        print("=" * 70)
        print()
        
        self.clock = pygame.time.Clock()
        self.running = True
        
        # Estados do jogo
        self.current_screen = "menu"
        self.selected_themes = []
        self.current_theme = None
        self.initial_time = 60
        
        # Inicializar telas
        self.menu_screen = MenuScreen(self.WINDOW_WIDTH, self.WINDOW_HEIGHT)
        self.category_screen = CategoryScreen(self.WINDOW_WIDTH, self.WINDOW_HEIGHT)
        self.setup_screen = None
        self.game_screen = None
        self.result_screen = None
    
    def run(self):
        while self.running:
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.running = False
                
                self.handle_event(event)
            
            self.update()
            self.draw()
            
            pygame.display.flip()
            self.clock.tick(60)
        
        pygame.quit()
        sys.exit()
    
    def handle_event(self, event):
        if self.current_screen == "menu":
            action = self.menu_screen.handle_event(event)
            if action == "start":
                self.current_screen = "category"
                
        elif self.current_screen == "category":
            action, data = self.category_screen.handle_event(event)
            if action == "play":
                self.selected_themes = data
                self.setup_screen = SetupScreen(self.WINDOW_WIDTH, self.WINDOW_HEIGHT, self.selected_themes)
                self.current_screen = "setup"
            elif action == "back":
                self.current_screen = "menu"
                
        elif self.current_screen == "setup":
            action, data = self.setup_screen.handle_event(event)
            if action == "start_game":
                self.current_theme = data["theme"]
                self.initial_time = data["time"]
                self.game_screen = GameScreen(self.WINDOW_WIDTH, self.WINDOW_HEIGHT, 
                                             self.current_theme, self.initial_time)
                self.current_screen = "game"
            elif action == "back":
                self.current_screen = "category"
                
        elif self.current_screen == "game":
            action, result = self.game_screen.handle_event(event)
            if action == "game_over":
                self.result_screen = ResultScreen(self.WINDOW_WIDTH, self.WINDOW_HEIGHT, result)
                self.current_screen = "result"
            elif action == "back":
                self.current_screen = "setup"
                
        elif self.current_screen == "result":
            action = self.result_screen.handle_event(event)
            if action == "menu":
                self.current_screen = "menu"
                self.selected_themes = []
                self.current_theme = None
            elif action == "play_again":
                if self.current_theme and self.current_theme in self.selected_themes:
                    self.selected_themes.remove(self.current_theme)
                
                if not self.selected_themes:
                    self.current_screen = "category"
                else:
                    self.setup_screen = SetupScreen(self.WINDOW_WIDTH, self.WINDOW_HEIGHT, self.selected_themes)
                    self.current_screen = "setup"
    
    def update(self):
        if self.current_screen == "game":
            result = self.game_screen.update()
            if result:
                action, game_result = result
                if action == "game_over":
                    self.result_screen = ResultScreen(self.WINDOW_WIDTH, self.WINDOW_HEIGHT, game_result)
                    self.current_screen = "result"
    
    def draw(self):
        self.screen.fill((255, 255, 255))
        
        if self.current_screen == "menu":
            self.menu_screen.draw(self.screen)
        elif self.current_screen == "category":
            self.category_screen.draw(self.screen)
        elif self.current_screen == "setup":
            self.setup_screen.draw(self.screen)
        elif self.current_screen == "game":
            self.game_screen.draw(self.screen)
        elif self.current_screen == "result":
            self.result_screen.draw(self.screen)

if __name__ == "__main__":
    print()
    print("🎮 TRAVA-LETRA - TESTE MOBILE")
    print()
    game = TravaLetraGameMobileTest()
    game.run()

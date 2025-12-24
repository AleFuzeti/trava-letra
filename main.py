import pygame
import sys
import os
from screens.menu_screen import MenuScreen
from screens.category_screen import CategoryScreen
from screens.setup_screen import SetupScreen
from screens.game_screen import GameScreen
from screens.result_screen import ResultScreen
from mobile_config import DEFAULT_MOBILE_VIEWPORT, TARGET_FPS

class TravaLetraGame:
    def __init__(self):
        pygame.init()
        
        # Detectar se está rodando em mobile ou forçar mobile via env
        self.is_mobile = bool(os.environ.get("FORCE_MOBILE", False)) or self._detect_mobile()

        # Configurações da janela (adaptativas)
        if self.is_mobile:
            # Fullscreen em mobile when deployed; when testing locally prefer display.Info
            try:
                info = pygame.display.Info()
                self.WINDOW_WIDTH = info.current_w
                self.WINDOW_HEIGHT = info.current_h
                self.screen = pygame.display.set_mode((self.WINDOW_WIDTH, self.WINDOW_HEIGHT), 
                                                      pygame.FULLSCREEN | pygame.SCALED)
            except Exception:
                # Fallback to default mobile viewport when display.Info not reliable
                self.WINDOW_WIDTH, self.WINDOW_HEIGHT = DEFAULT_MOBILE_VIEWPORT
                self.screen = pygame.display.set_mode((self.WINDOW_WIDTH, self.WINDOW_HEIGHT))
        else:
            # Janela fixa em desktop
            self.WINDOW_WIDTH = 800
            self.WINDOW_HEIGHT = 600
            self.screen = pygame.display.set_mode((self.WINDOW_WIDTH, self.WINDOW_HEIGHT))
        
        pygame.display.set_caption("Trava-Letra")
        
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
        
    def _detect_mobile(self):
        """Detecta se está rodando em dispositivo mobile"""
        return os.environ.get('ANDROID_BOOTLOGO', False) or \
               os.environ.get('ANDROID_ROOT', False) or \
               'android' in sys.platform.lower()
    
    def _convert_touch_to_mouse(self, event):
        """Converte eventos touch em eventos mouse para compatibilidade"""
        if event.type == pygame.FINGERDOWN:
            # Touch down = Mouse down
            x = int(event.x * self.WINDOW_WIDTH)
            y = int(event.y * self.WINDOW_HEIGHT)
            return pygame.event.Event(pygame.MOUSEBUTTONDOWN, {'pos': (x, y), 'button': 1})
        elif event.type == pygame.FINGERUP:
            # Touch up = Mouse up
            x = int(event.x * self.WINDOW_WIDTH)
            y = int(event.y * self.WINDOW_HEIGHT)
            return pygame.event.Event(pygame.MOUSEBUTTONUP, {'pos': (x, y), 'button': 1})
        elif event.type == pygame.FINGERMOTION:
            # Touch motion = Mouse motion
            x = int(event.x * self.WINDOW_WIDTH)
            y = int(event.y * self.WINDOW_HEIGHT)
            return pygame.event.Event(pygame.MOUSEMOTION, {'pos': (x, y)})
        return None
    
    def run(self):
        while self.running:
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    self.running = False
                
                # Converter eventos touch para mouse em mobile
                if self.is_mobile:
                    mouse_event = self._convert_touch_to_mouse(event)
                    if mouse_event:
                        self.handle_event(mouse_event)
                    elif event.type == pygame.KEYDOWN:
                        self.handle_event(event)
                else:
                    self.handle_event(event)
            
            self.update()
            self.draw()
            
            pygame.display.flip()
            # Frame cap adjusted for mobile battery friendliness
            self.clock.tick(TARGET_FPS)
        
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
                # Remover o tema jogado da lista
                if self.current_theme and self.current_theme in self.selected_themes:
                    self.selected_themes.remove(self.current_theme)
                
                # Se não há mais temas, voltar para seleção de categorias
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
    game = TravaLetraGame()
    game.run()

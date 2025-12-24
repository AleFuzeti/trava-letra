import pygame
from screens.font_utils import load_font


class ResultScreen:
    def __init__(self, width, height, result):
        self.width = width
        self.height = height
        self.result = result
        
        # Cores
        self.bg_color = (240, 240, 250)
        self.win_color = (50, 200, 50)
        self.lose_color = (200, 50, 50)
        self.button_color = (80, 150, 230)
        self.button_hover_color = (100, 170, 250)
        
        # Fontes responsivas (preferir Comic Sans com fallback)
        preferred = ['Comic Sans MS', 'ComicSansMS', 'comicsansms', 'ComicSans']
        title_size = max(28, self.height // 12)
        button_size = max(16, self.height // 30)

        self.title_font = load_font(preferred, title_size, bold=True)
        self.button_font = load_font(preferred, button_size, bold=True)

        # Botões (tamanho responsivo)
        button_width = min(360, max(160, width // 3))
        button_height = max(44, height // 14)
        spacing = max(20, width // 40)
        total_width = button_width * 2 + spacing
        start_x = (width - total_width) // 2

        self.menu_button = pygame.Rect(start_x, height // 2 + 50, button_width, button_height)
        self.play_again_button = pygame.Rect(start_x + button_width + spacing, height // 2 + 50,
                            button_width, button_height)
        
        # Hover
        self.hovered_button = None
    
    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.hovered_button = None
            if self.menu_button.collidepoint(event.pos):
                self.hovered_button = "menu"
            elif self.play_again_button.collidepoint(event.pos):
                self.hovered_button = "play_again"
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.menu_button.collidepoint(event.pos):
                return "menu"
            elif self.play_again_button.collidepoint(event.pos):
                return "play_again"
        
        return None
    
    def draw(self, screen):
        screen.fill(self.bg_color)
        
        # Mensagem
        if self.result == "win":
            message = "VOCÊS GANHARAM!"
            color = self.win_color
        else:
            message = "VOCÊ PERDEU!"
            color = self.lose_color
        
        title_text = self.title_font.render(message, True, color)
        title_rect = title_text.get_rect(center=(self.width // 2, self.height // 2 - 50))
        screen.blit(title_text, title_rect)
        
        # Botão menu
        color = self.button_hover_color if self.hovered_button == "menu" else self.button_color
        pygame.draw.rect(screen, color, self.menu_button, border_radius=10)
        menu_text = self.button_font.render("Menu", True, (255, 255, 255))
        menu_text_rect = menu_text.get_rect(center=self.menu_button.center)
        screen.blit(menu_text, menu_text_rect)
        
        # Botão jogar novamente
        color = self.button_hover_color if self.hovered_button == "play_again" else self.button_color
        pygame.draw.rect(screen, color, self.play_again_button, border_radius=10)
        play_text = self.button_font.render("Jogar Novamente", True, (255, 255, 255))
        play_text_rect = play_text.get_rect(center=self.play_again_button.center)
        screen.blit(play_text, play_text_rect)

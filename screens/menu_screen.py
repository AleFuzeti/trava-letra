import pygame
from screens.font_utils import load_font


class MenuScreen:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        
        # Cores
        self.bg_color = (240, 240, 250)
        self.title_color = (50, 50, 150)
        self.button_color = (80, 150, 230)
        self.button_hover_color = (100, 170, 250)
        self.text_color = (255, 255, 255)
        self.footer_color = (100, 100, 100)
        
        # Fontes responsivas (preferir Comic Sans com fallback seguro)
        preferred = ['Comic Sans MS', 'ComicSansMS', 'comicsansms', 'ComicSans']
        title_size = max(28, self.height // 10)
        button_h = max(48, self.height // 12)
        button_size = max(18, button_h * 2 // 3)
        footer_size = max(14, self.height // 40)

        self.title_font = load_font(preferred, title_size, bold=True)
        self.button_font = load_font(preferred, button_size, bold=True)
        self.footer_font = load_font(preferred, footer_size, bold=False)
        
        # Botão iniciar (tamanho responsivo)
        self.button_width = min(420, max(200, width // 3))
        self.button_height = max(48, height // 12)
        self.button_rect = pygame.Rect(
            (width - self.button_width) // 2,
            height // 2,
            self.button_width,
            self.button_height
        )
        
        self.button_hovered = False
    
    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.button_hovered = self.button_rect.collidepoint(event.pos)
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.button_rect.collidepoint(event.pos):
                return "start"
        
        return None
    
    def draw(self, screen):
        screen.fill(self.bg_color)
        
        # Título
        title_text = self.title_font.render("TRAVA-LETRA", True, self.title_color)
        title_rect = title_text.get_rect(center=(self.width // 2, self.height // 3))
        screen.blit(title_text, title_rect)
        
        # Botão iniciar
        button_color = self.button_hover_color if self.button_hovered else self.button_color
        pygame.draw.rect(screen, button_color, self.button_rect, border_radius=15)
        
        button_text = self.button_font.render("INICIAR", True, self.text_color)
        button_text_rect = button_text.get_rect(center=self.button_rect.center)
        screen.blit(button_text, button_text_rect)
        
        # Footer
        footer_text = self.footer_font.render("@fuzeti_ale", True, self.footer_color)
        footer_rect = footer_text.get_rect(center=(self.width // 2, self.height - 30))
        screen.blit(footer_text, footer_rect)

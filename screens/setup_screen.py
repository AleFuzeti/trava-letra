import pygame
import random
from screens.font_utils import load_font


class SetupScreen:
    def __init__(self, width, height, themes):
        self.width = width
        self.height = height
        self.themes = themes.copy()
        self.available_themes = themes.copy()
        
        # Cores
        self.bg_color = (240, 240, 250)
        self.title_color = (50, 50, 150)
        self.theme_color = (100, 50, 200)
        self.button_color = (80, 150, 230)
        self.button_hover_color = (100, 170, 250)
        self.button_time_color = (150, 150, 150)
        
        # Fontes responsivas (preferir Comic Sans com fallback)
        preferred = ['Comic Sans MS', 'ComicSansMS', 'comicsansms', 'ComicSans']
        title_size = max(24, self.height // 16)
        theme_size = max(20, self.height // 16)
        time_size = max(28, self.height // 10)
        button_size = max(16, self.height // 30)
        label_size = max(14, self.height // 40)

        self.title_font = load_font(preferred, title_size, bold=True)
        self.theme_font = load_font(preferred, theme_size, bold=True)
        self.time_font = load_font(preferred, time_size, bold=True)
        self.button_font = load_font(preferred, button_size, bold=True)
        self.label_font = load_font(preferred, label_size, bold=False)
        # Fonte maior para os rótulos dos botões de tempo
        self.time_button_font = load_font(preferred, max(20, self.height // 24), bold=True)
        
        # Tempo inicial
        self.time = 60
        
        # Tema atual
        self.current_theme = None
        self.is_free_theme = False  # Flag para tema livre
        self.free_theme_text = ""  # Texto digitado para tema livre
        self.draw_new_theme()
        
        # Botões (tamanhos responsivos)
        self.button_width = min(360, max(180, width // 3))
        self.button_height = max(44, height // 14)

        # Botão sortear tema e tema livre (lado a lado)
        btn_small_width = min(280, max(140, (width - 40) // 3))
        spacing = max(12, width // 60)
        total_width = btn_small_width * 2 + spacing
        start_x = (width - total_width) // 2

        self.sort_button = pygame.Rect(start_x, 210, btn_small_width, self.button_height)
        self.free_theme_button = pygame.Rect(start_x + btn_small_width + spacing, 210,
                                             btn_small_width, self.button_height)

        # Botões de tempo (distribuídos ao redor do centro)
        time_y = max(350, height // 6)
        spacing_time = max(40, width // 12)
        btn_w = max(65, width // 15)
        btn_h = max(50, height // 15)
        center_x = width // 2
        # Colocar botões de decremento à esquerda e incremento à direita
        self.minus_30_button = pygame.Rect(center_x - spacing_time * 2 - btn_w // 2, time_y, btn_w, btn_h)
        self.minus_10_button = pygame.Rect(center_x - spacing_time - btn_w // 2, time_y, btn_w, btn_h)
        self.plus_10_button = pygame.Rect(center_x + spacing_time - btn_w // 2, time_y, btn_w, btn_h)
        self.plus_30_button = pygame.Rect(center_x + spacing_time * 2 - btn_w // 2, time_y, btn_w, btn_h)

        # Botão voltar (canto inferior esquerdo)
        self.back_button = pygame.Rect(20, height - (self.button_height + 20), max(100, width // 8), self.button_height)

        # Botão iniciar
        self.start_button = pygame.Rect(
            (width - self.button_width) // 2,
            height - (self.button_height + 20),
            self.button_width,
            self.button_height
        )
        
        # Estados de hover
        self.hovered_button = None
    
    def draw_new_theme(self):
        if self.available_themes:
            self.current_theme = random.choice(self.available_themes)
            self.available_themes.remove(self.current_theme)
        else:
            # Recarregar temas se acabarem
            self.available_themes = self.themes.copy()
            if self.available_themes:
                self.current_theme = random.choice(self.available_themes)
                self.available_themes.remove(self.current_theme)
    
    def handle_event(self, event):
        # Tratar digitação para tema livre
        if self.is_free_theme and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE:
                self.free_theme_text = self.free_theme_text[:-1]
            elif event.key == pygame.K_RETURN:
                if self.free_theme_text.strip():
                    self.current_theme = self.free_theme_text.strip()
                    self.is_free_theme = False
            elif event.key == pygame.K_ESCAPE:
                self.is_free_theme = False
                self.free_theme_text = ""
            elif len(self.free_theme_text) < 40:  # Limite de caracteres
                self.free_theme_text += event.unicode
        
        if event.type == pygame.MOUSEMOTION:
            pos = event.pos
            self.hovered_button = None
            
            if self.sort_button.collidepoint(pos):
                self.hovered_button = "sort"
            elif self.free_theme_button.collidepoint(pos):
                self.hovered_button = "free"
            elif self.back_button.collidepoint(pos):
                self.hovered_button = "back"
            elif self.minus_30_button.collidepoint(pos):
                self.hovered_button = "minus_30"
            elif self.minus_10_button.collidepoint(pos):
                self.hovered_button = "minus_10"
            elif self.plus_10_button.collidepoint(pos):
                self.hovered_button = "plus_10"
            elif self.plus_30_button.collidepoint(pos):
                self.hovered_button = "plus_30"
            elif self.start_button.collidepoint(pos):
                self.hovered_button = "start"
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = event.pos
            
            if self.sort_button.collidepoint(pos):
                if not self.is_free_theme:
                    self.draw_new_theme()
            
            elif self.free_theme_button.collidepoint(pos):
                self.is_free_theme = True
                self.free_theme_text = ""
            
            elif self.back_button.collidepoint(pos):
                return "back", None
            
            elif self.minus_30_button.collidepoint(pos):
                self.time = max(10, self.time - 30)
            
            elif self.minus_10_button.collidepoint(pos):
                self.time = max(10, self.time - 10)
            
            elif self.plus_10_button.collidepoint(pos):
                self.time = min(999, self.time + 10)
            
            elif self.plus_30_button.collidepoint(pos):
                self.time = min(999, self.time + 30)
            
            elif self.start_button.collidepoint(pos):
                return "start_game", {"theme": self.current_theme, "time": self.time}
        
        return None, None
    
    def draw(self, screen):
        screen.fill(self.bg_color)
        
        # Título
        title_text = self.title_font.render("Configuração", True, self.title_color)
        title_rect = title_text.get_rect(center=(self.width // 2, 40))
        screen.blit(title_text, title_rect)
        
        # Tema atual ou input de tema livre
        label_text = self.label_font.render("Tema:", True, self.title_color)
        screen.blit(label_text, (self.width // 2 - label_text.get_width() // 2, 100))
        
        if self.is_free_theme:
            # Mostrar input de texto
            display_text = self.free_theme_text + "_"
            theme_text = self.theme_font.render(display_text, True, self.theme_color)
            theme_rect = theme_text.get_rect(center=(self.width // 2, 150))
            screen.blit(theme_text, theme_rect)
            
            # Instruções
            instruction = self.label_font.render("Digite o tema e pressione Enter", True, (100, 100, 100))
            inst_rect = instruction.get_rect(center=(self.width // 2, 185))
            screen.blit(instruction, inst_rect)
        else:
            theme_text = self.theme_font.render(self.current_theme or "Nenhum", True, self.theme_color)
            theme_rect = theme_text.get_rect(center=(self.width // 2, 150))
            screen.blit(theme_text, theme_rect)
        
        # Botão sortear tema
        color = self.button_hover_color if self.hovered_button == "sort" else self.button_color
        pygame.draw.rect(screen, color, self.sort_button, border_radius=10)
        sort_text = self.button_font.render("Sortear", True, (255, 255, 255))
        sort_text_rect = sort_text.get_rect(center=self.sort_button.center)
        screen.blit(sort_text, sort_text_rect)
        
        # Botão tema livre
        color = self.button_hover_color if self.hovered_button == "free" else self.button_color
        pygame.draw.rect(screen, color, self.free_theme_button, border_radius=10)
        free_text = self.button_font.render("Tema Livre", True, (255, 255, 255))
        free_text_rect = free_text.get_rect(center=self.free_theme_button.center)
        screen.blit(free_text, free_text_rect)
        
        # Tempo
        label_text = self.label_font.render("Tempo:", True, self.title_color)
        screen.blit(label_text, (self.width // 2 - label_text.get_width() // 2, 300))
        
        time_text = self.time_font.render(f"{self.time}s", True, self.theme_color)
        time_rect = time_text.get_rect(center=(self.width // 2, 440))
        screen.blit(time_text, time_rect)
        
        # Botões de tempo
        # Ordem visual: decrementos à esquerda, incrementos à direita
        buttons = [
            (self.minus_30_button, "-30s", "minus_30"),
            (self.minus_10_button, "-10s", "minus_10"),
            (self.plus_10_button, "+10s", "plus_10"),
            (self.plus_30_button, "+30s", "plus_30")
        ]
        
        for button_rect, text, button_id in buttons:
            color = self.button_hover_color if self.hovered_button == button_id else self.button_time_color
            pygame.draw.rect(screen, color, button_rect, border_radius=30)
            btn_text = self.time_button_font.render(text, True, (255, 255, 255))
            btn_text_rect = btn_text.get_rect(center=button_rect.center)
            screen.blit(btn_text, btn_text_rect)
        
        # Botão iniciar
        color = self.button_hover_color if self.hovered_button == "start" else self.button_color
        pygame.draw.rect(screen, color, self.start_button, border_radius=10)
        start_text = self.button_font.render("INICIAR", True, (255, 255, 255))
        start_text_rect = start_text.get_rect(center=self.start_button.center)
        screen.blit(start_text, start_text_rect)
        
        # Botão voltar
        color = self.button_hover_color if self.hovered_button == "back" else self.button_color
        pygame.draw.rect(screen, color, self.back_button, border_radius=10)
        back_text = self.button_font.render("Voltar", True, (255, 255, 255))
        back_text_rect = back_text.get_rect(center=self.back_button.center)
        screen.blit(back_text, back_text_rect)

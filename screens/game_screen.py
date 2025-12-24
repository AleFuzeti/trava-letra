import pygame
from screens.font_utils import load_font
from screens.sound_manager import SoundManager


class GameScreen:
    def __init__(self, width, height, theme, initial_time):
        self.width = width
        self.height = height
        self.theme = theme
        self.time_left = initial_time
        
        # Cores
        self.bg_color = (240, 240, 250)
        self.theme_color = (50, 50, 150)
        self.timer_color = (200, 50, 50)
        self.timer_warning_color = (255, 0, 0)
        self.letter_color = (80, 150, 230)
        self.letter_hover_color = (100, 170, 250)
        
        # Fontes (preferir Comic Sans com fallback)
        preferred = ['Comic Sans MS', 'ComicSansMS', 'comicsansms', 'ComicSans']
        self.theme_font = load_font(preferred, 48, bold=True)
        self.timer_font = load_font(preferred, 60, bold=True)
        self.letter_font = load_font(preferred, 48, bold=True)
        
        # Letras (sem Y)
        self.letters = list("ABCDEFGHIJKLMNOPQRSTUVWXZ")
        self.active_letters = self.letters.copy()
        
        # Organizar letras em linhas
        self.letter_buttons = {}
        self.setup_letter_buttons()
        
        # Timer
        self.last_tick = pygame.time.get_ticks()
        self.game_over = False
        self.result = None
        # Audio
        self.sound_manager = SoundManager()
        picks = self.sound_manager.pick_for_game() if self.sound_manager.available else {"skow": None, "fast": None, "alarm": None, "victory": None, "mega": None}
        self.sound_skow = picks.get("skow")
        self.sound_fast = picks.get("fast")
        self.sound_alarm = picks.get("alarm")
        self.sound_victory = picks.get("victory")
        self.sound_mega = picks.get("mega")
        self._fast_played = False
        # Iniciar loop de background apropriado ao tempo inicial
        try:
            if self.time_left > 30:
                if self.sound_skow:
                    self.sound_manager.start_loop(self.sound_skow, category="skow")
                    try:
                        self.sound_manager._bg_channel.set_volume(self.sound_manager.volumes.get("skow", 1.0))
                    except Exception:
                        pass
            elif self.time_left > 10:
                if self.sound_fast:
                    self.sound_manager.start_loop(self.sound_fast, category="fast")
                    try:
                        self.sound_manager._bg_channel.set_volume(self.sound_manager.volumes.get("fast", 1.0))
                    except Exception:
                        pass
            elif self.time_left > 0:
                if self.sound_mega:
                    self.sound_manager.start_loop(self.sound_mega, category="mega")
                    try:
                        self.sound_manager._bg_channel.set_volume(self.sound_manager.volumes.get("mega", 1.0))
                    except Exception:
                        pass
            else:
                # tempo já zerado ou negativo ao iniciar: tocar alarme
                if self.sound_alarm:
                    self.sound_manager.play_alarm(self.sound_alarm, maxtime_ms=5000, category="alarm")
                else:
                    self.sound_manager.stop_loop()
        except Exception:
            pass
        
        # Hover
        self.hovered_letter = None
    
    def setup_letter_buttons(self):
        # Dividir letras em grupos
        groups = [
            self.letters[0:5],   # A-E
            self.letters[5:10],  # F-J
            self.letters[10:15], # K-O
            self.letters[15:20], # P-T
            self.letters[20:]    # U-Z (sem Y)
        ]
        
        button_height = 60
        margin = 10
        start_y = 150
        
        for i, group in enumerate(groups):
            y = start_y + i * (button_height + margin)
            button_width = (self.width - margin * (len(group) + 1)) // len(group)
            
            for j, letter in enumerate(group):
                x = margin + j * (button_width + margin)
                self.letter_buttons[letter] = pygame.Rect(x, y, button_width, button_height)
    
    def handle_event(self, event):
        if self.game_over:
            return None, None
        
        if event.type == pygame.MOUSEMOTION:
            self.hovered_letter = None
            for letter in self.active_letters:
                if self.letter_buttons[letter].collidepoint(event.pos):
                    self.hovered_letter = letter
                    break
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            for letter in self.active_letters:
                if self.letter_buttons[letter].collidepoint(event.pos):
                    self.active_letters.remove(letter)
                    
                    # Adicionar 3s se faltam menos de 10s
                    if self.time_left < 10:
                        self.time_left += 3
                    
                    # Verificar vitória
                    if not self.active_letters:
                        # Tocar som de vitória (máximo 5s) e encerrar partida
                        try:
                            if self.sound_victory:
                                self.sound_manager.play_alarm(self.sound_victory, maxtime_ms=5000, category="victory")
                            else:
                                self.sound_manager.stop_loop()
                        except Exception:
                            pass

                        self.game_over = True
                        self.result = "win"
                        return "game_over", self.result
                    break
        
        return None, None
    
    def update(self):
        if self.game_over:
            return
        
        # Atualizar timer
        current_time = pygame.time.get_ticks()
        if current_time - self.last_tick >= 1000:
            self.time_left -= 1
            self.last_tick = current_time

            # Quando faltar 30s, trocar para loop de aviso (fast)
            if self.time_left == 30:
                try:
                    if self.sound_fast:
                        self.sound_manager.start_loop(self.sound_fast, category="fast")
                        try:
                            self.sound_manager._bg_channel.set_volume(self.sound_manager.volumes.get("fast", 1.0))
                        except Exception:
                            pass
                except Exception:
                    pass

            # Quando faltar 10s, trocar para loop 'mega'
            if self.time_left == 10:
                try:
                    if self.sound_mega:
                        self.sound_manager.start_loop(self.sound_mega, category="mega")
                        try:
                            self.sound_manager._bg_channel.set_volume(self.sound_manager.volumes.get("mega", 1.0))
                        except Exception:
                            pass
                except Exception:
                    pass

            # Quando o tempo chega a zero, parar loop e tocar alarme (até 5s)
            if self.time_left <= 0:
                try:
                    if self.sound_alarm:
                        # play_alarm para tocar até 5s
                        self.sound_manager.play_alarm(self.sound_alarm, maxtime_ms=5000, category="alarm")
                    else:
                        # garantir que o loop pare
                        self.sound_manager.stop_loop()
                except Exception:
                    pass

                self.game_over = True
                self.result = "lose"
                return "game_over", self.result
        
        return None, None
    
    def draw(self, screen):
        screen.fill(self.bg_color)
        
        # Tema
        theme_text = self.theme_font.render(self.theme, True, self.theme_color)
        theme_rect = theme_text.get_rect(center=(self.width // 2, 40))
        screen.blit(theme_text, theme_rect)
        
        # Timer
        timer_color = self.timer_warning_color if self.time_left < 10 else self.timer_color
        timer_text = self.timer_font.render(f"{self.time_left}s", True, timer_color)
        timer_rect = timer_text.get_rect(center=(self.width // 2, 100))
        screen.blit(timer_text, timer_rect)
        
        # Letras
        for letter in self.active_letters:
            button_rect = self.letter_buttons[letter]
            
            # Cor do botão
            if self.hovered_letter == letter:
                color = self.letter_hover_color
            else:
                color = self.letter_color
            
            pygame.draw.rect(screen, color, button_rect, border_radius=10)
            
            # Letra
            letter_text = self.letter_font.render(letter, True, (255, 255, 255))
            letter_text_rect = letter_text.get_rect(center=button_rect.center)
            screen.blit(letter_text, letter_text_rect)

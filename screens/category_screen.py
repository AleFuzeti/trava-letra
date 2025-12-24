import pygame
from screens.font_utils import load_font


class CheckBox:
    def __init__(self, x, y, size, label, font, is_parent=False):
        self.rect = pygame.Rect(x, y, size, size-2)
        self.checked = False
        self.label = label
        self.font = font
        self.is_parent = is_parent
        self.hovered = False
        
    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                self.checked = not self.checked
                return True
        return False
    
    def draw(self, screen):
        # Caixa
        color = (100, 100, 100) if not self.hovered else (150, 150, 150)
        pygame.draw.rect(screen, color, self.rect, 2)
        
        if self.checked:
            pygame.draw.line(screen, (50, 200, 50), 
                           (self.rect.left + 3, self.rect.top + 3),
                           (self.rect.right - 3, self.rect.bottom - 3), 3)
            pygame.draw.line(screen, (50, 200, 50),
                           (self.rect.right - 3, self.rect.top + 3),
                           (self.rect.left + 3, self.rect.bottom - 3), 3)
        
        # Label
        font_color = (50, 50, 50) if not self.is_parent else (30, 30, 100)
        text = self.font.render(self.label, True, font_color)
        screen.blit(text, (self.rect.right + 10, self.rect.top))

class CategoryScreen:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        
        # Cores
        self.bg_color = (240, 240, 250)
        self.title_color = (50, 50, 150)
        self.button_color = (80, 150, 230)
        self.button_hover_color = (100, 170, 250)
        
        # Fontes (usar fonte padrão do Pygame para compatibilidade Android)
        try:
            # Tentar Comic Sans MS (Windows)
            self.title_font = pygame.font.SysFont('Comic Sans MS', 50, bold=True)
            self.category_font = pygame.font.SysFont('Comic Sans MS', 32, bold=True)
            self.item_font = pygame.font.SysFont('Comic Sans MS', 28)
            self.button_font = pygame.font.SysFont('Comic Sans MS', 40, bold=True)
        except:
            # Fallback para fonte padrão (Android/Linux)
            self.title_font = pygame.font.Font(None, 50)
            self.category_font = pygame.font.Font(None, 32)
            self.item_font = pygame.font.Font(None, 28)
            self.button_font = pygame.font.Font(None, 40)
        
        # Categorias e temas (atualizadas)
        self.categories = {
            "Tradicionais": [
                "Cor",
                "Animal",
                "Comida",
                "Objeto",
                "Profissão",
                "Parte do corpo",
                "Nome",
                "CEP",
                "Marca",
                "Minha sogra é",
            ],

            "Pessoas, Personagens e Identidades": [
                "Personagem",
                "Heróis",
                "Vilões",
                "Famoso",
                "Atletas",
                "Figuras históricas",
                "YouTuber",
                "Time",
                "Pokémon",
            ],

            "Cultura, Entretenimento e Mídia": [
                "Filme ou Série",
                "Programa de TV",
                "Música",
                "Desenho",
                "Livros",
                "Video games",
                "App",
                "Instrumento musical",
            ],

            "Lugares e Ambientes": [
                "Lojas",
                "O que tem na praia",
                "O que tem na floresta",
                "O que tem no oceano",
                "O que tem na fazenda",
                "O que tem no circo",
                "O que tem no museu",
                "O que tem na festa",
                "O que tem no banheiro",
                "O que tem no casamento",
                "Nesse quarto tem",
            ],

            "Objetos": [
                "Eletrônicos",
                "Utensílios de cozinha",
                "Utensílios de escritório",
                "Brinquedos",
                "Móveis",
                "Coisas moles",
                "Coisas duras",
                "Coisas molhadas",
                "Coisas grudentas",
                "Coisas quentes",
                "Coisas frias",
                "Coisas altas",
                "Coisas retas",
                "Coisas fedorentas",
                "Coisas cheirosas",
                "Coisas assustadoras",
            ],

            "Natureza, Corpo e Saúde": [
                "Plantas e árvores",
                "Raça de cachorros e gatos",
                "Emoções",
                "Hábitos ruins",
                "Motivos para fazer terapia",
                "Nome de remédio",
            ],

            "Cores": [
                "Algo Azul",
                "Algo Amarelo",
                "Algo Verde",
                "Algo Vermelho",
                "Algo Roxo",
                "Algo Laranja",
                "Algo Rosa",
                "Algo Preto",
                "Algo Branco",
            ],

            "Palavras": [
                "Palavra com 3 letras",
                "Palavra com 4 letras",
                "Palavra com 5 letras",
                "Xingamentos",
            ],

            "Criativos": [
                "Pior presente de aniversário",
                "O que não fazer no primeiro encontro",
                "Red flag em relacionamento",
                "Monstros e criaturas mitológicas",
                "Deveria ser crime",
                "Coisa de rico",
            ],
        }
        
        # Estado de expansão
        self.expanded = {cat: False for cat in self.categories}
        
        # Checkboxes
        self.checkboxes = {}
        # Header height e offset dos checkboxes (iniciar logo abaixo do header)
        self.header_h = max(64, self.title_font.get_height() + 20)
        self.checkbox_offset = self.header_h + 10
        # Botão selecionar tudo (dimensões; posição será calculada perto do botão play)
        self.select_all_btn_w = 120
        self.select_all_btn_h = max(32, self.header_h - 28)
        self.select_all_label = "Tudo"
        self.select_all_button = pygame.Rect(0, 0, self.select_all_btn_w, self.select_all_btn_h)
        self.select_all_hovered = False
        self.setup_checkboxes()
        
        # Scroll
        self.scroll_offset = 0
        self.max_scroll = 0
        
        # Botão play (restaurado ao tamanho original)
        self.play_button = pygame.Rect(width // 2 - 120, height - 90, 240, 60)
        self.play_hovered = False
        
    def setup_checkboxes(self):
        checkbox_size = 40
        x_parent = 50
        x_child = 90
        
        for category, items in self.categories.items():
            self.checkboxes[category] = {
                "checkbox": CheckBox(x_parent, 0, checkbox_size, category,
                                       self.category_font, is_parent=True),
                # expand_rect terá a mesma altura do checkbox para facilitar alinhamento
                "expand_rect": pygame.Rect(x_parent - (checkbox_size + 12), 0, checkbox_size, checkbox_size),
                "items": {}
            }
            
            # Checkboxes dos itens
            for item in items:
                self.checkboxes[category]["items"][item] = CheckBox(
                    x_child, 0, checkbox_size - 5, item, self.item_font
                )
        
        self.recalculate_positions()
    
    def recalculate_positions(self):
        """Recalcula as posições baseado no estado de expansão"""
        y_pos = self.checkbox_offset
        
        for category, data in self.checkboxes.items():
            # Posição da categoria
            data["checkbox"].rect.y = y_pos
            data["expand_rect"].y = y_pos
            y_pos += 40
            
            # Posições dos itens (apenas se expandido)
            if self.expanded[category]:
                for item_checkbox in data["items"].values():
                    item_checkbox.rect.y = y_pos
                    y_pos += 35
        
        self.max_scroll = max(0, y_pos - self.height + 100)
    
    def handle_event(self, event):
        # Scroll
        if event.type == pygame.MOUSEWHEEL:
            self.scroll_offset = max(0, min(self.max_scroll, self.scroll_offset - event.y * 20))
        
        # Botão play hover
        if event.type == pygame.MOUSEMOTION:
            self.play_hovered = self.play_button.collidepoint(event.pos)

        # Recalcular posição do botão Select-All perto do canto inferior direito acima do botão play
        try:
            btn_x = self.width - self.select_all_btn_w - 16
            btn_y = self.play_button.top - self.select_all_btn_h - 10
            self.select_all_button = pygame.Rect(btn_x, btn_y, self.select_all_btn_w, self.select_all_btn_h)
        except Exception:
            # fallback: usar posição fixa no canto inferior direito
            self.select_all_button = pygame.Rect(self.width - self.select_all_btn_w - 16, self.height - self.select_all_btn_h - 20, self.select_all_btn_w, self.select_all_btn_h)

        # Hover/select-all
        if event.type == pygame.MOUSEMOTION:
            self.select_all_hovered = self.select_all_button.collidepoint(event.pos)

        if event.type == pygame.MOUSEBUTTONDOWN:
            # clicar no selecionar tudo
            if self.select_all_button.collidepoint(event.pos):
                self._toggle_select_all()
                return None, None
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.play_button.collidepoint(event.pos):
                selected = self.get_selected_themes()
                if selected:
                    return "play", selected
                return None, None
        
        # Checkboxes e expansão
        for category, data in self.checkboxes.items():
            # Botão de expansão
            expand_rect = data["expand_rect"].copy()
            expand_rect.y -= self.scroll_offset
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                if expand_rect.collidepoint(event.pos):
                    self.expanded[category] = not self.expanded[category]
                    self.recalculate_positions()
                    return None, None
            
            # Checkbox da categoria
            checkbox = data["checkbox"]
            original_y = checkbox.rect.y
            checkbox.rect.y = original_y - self.scroll_offset
            
            if checkbox.handle_event(event):
                # Selecionar/desselecionar todos os itens
                for item_checkbox in data["items"].values():
                    item_checkbox.checked = checkbox.checked
            
            checkbox.rect.y = original_y
            
            # Checkboxes dos itens (se expandido)
            if self.expanded[category]:
                for item_checkbox in data["items"].values():
                    original_y = item_checkbox.rect.y
                    item_checkbox.rect.y = original_y - self.scroll_offset
                    
                    if item_checkbox.handle_event(event):
                        # Atualizar checkbox da categoria
                        all_checked = all(cb.checked for cb in data["items"].values())
                        data["checkbox"].checked = all_checked
                    
                    item_checkbox.rect.y = original_y
        
        return None, None
    
    def get_selected_themes(self):
        selected = []
        for category, data in self.checkboxes.items():
            for item, checkbox in data["items"].items():
                if checkbox.checked:
                    selected.append(item)
        return selected

    def _toggle_select_all(self):
        """Seleciona todos os itens se houver algum desmarcado; caso contrário desmarca tudo."""
        any_unchecked = False
        for category, data in self.checkboxes.items():
            for cb in data["items"].values():
                if not cb.checked:
                    any_unchecked = True
                    break
            if any_unchecked:
                break

        for category, data in self.checkboxes.items():
            for cb in data["items"].values():
                cb.checked = True if any_unchecked else False

            # atualizar checkbox pai
            data["checkbox"].checked = all(cb.checked for cb in data["items"].values())
    
    def draw(self, screen):
        screen.fill(self.bg_color)
        
        # Criar superfície para scroll (usada para limpar área abaixo)
        scroll_surface = pygame.Surface((self.width, self.height - 150))
        scroll_surface.fill(self.bg_color)
        
        # Desenhar categorias e itens
        for category, data in self.checkboxes.items():
            # Botão de expansão
            expand_rect = data["expand_rect"].copy()
            expand_rect.y -= self.scroll_offset
            
            if -40 < expand_rect.y < self.height - 100:
                # Usar '∨' para expandido e '>' para recolhido
                symbol = "v" if self.expanded[category] else ">"
                expand_text = self.category_font.render(symbol, True, (50, 50, 50))
                # Centralizar o símbolo no centro do expand_rect para alinhamento vertical
                sym_rect = expand_text.get_rect(center=expand_rect.center)
                screen.blit(expand_text, sym_rect.topleft)
            
            # Checkbox da categoria
            checkbox = data["checkbox"]
            original_y = checkbox.rect.y
            checkbox.rect.y = original_y - self.scroll_offset
            
            if -40 < checkbox.rect.y < self.height - 100:
                checkbox.draw(screen)
            
            checkbox.rect.y = original_y
            
            # Itens (se expandido)
            if self.expanded[category]:
                for item_checkbox in data["items"].values():
                    original_y = item_checkbox.rect.y
                    item_checkbox.rect.y = original_y - self.scroll_offset
                    
                    if -40 < item_checkbox.rect.y < self.height - 100:
                        item_checkbox.draw(screen)
                    
                    item_checkbox.rect.y = original_y
        
        # Desenhar header sobre as categorias para evitar sobreposição com o título
        header_h = self.header_h
        header_color = (230, 230, 240)
        header_rect = pygame.Rect(0, 0, self.width, header_h)
        pygame.draw.rect(screen, header_color, header_rect)
        title_text = self.title_font.render("Selecione os Temas", True, self.title_color)
        title_rect = title_text.get_rect(center=(self.width // 2, header_h // 2))
        screen.blit(title_text, title_rect)

        # Desenhar botão selecionar-tudo no canto inferior direito (posição recalculada em handle_event)
        btn_color = self.button_hover_color if self.select_all_hovered else self.button_color
        pygame.draw.rect(screen, btn_color, self.select_all_button, border_radius=8)
        sel_text = self.item_font.render(self.select_all_label, True, (255, 255, 255))
        sel_rect = sel_text.get_rect(center=self.select_all_button.center)
        screen.blit(sel_text, sel_rect)

        # Botão play
        button_color = self.button_hover_color if self.play_hovered else self.button_color
        pygame.draw.rect(screen, button_color, self.play_button, border_radius=10)
        
        play_text = self.button_font.render("JOGAR", True, (255, 255, 255))
        play_text_rect = play_text.get_rect(center=self.play_button.center)
        screen.blit(play_text, play_text_rect)

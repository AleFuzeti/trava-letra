import pygame


def load_font(preferred_names, size, bold=False):
    """Tenta carregar uma fonte preferida (várias variações) e faz fallback para a fonte padrão.

    preferred_names: lista de nomes (strings) a tentar com `pygame.font.match_font`.
    """
    # Garantir que o módulo de fontes do pygame está inicializado
    try:
        if not pygame.get_init():
            pygame.init()
        if not pygame.font.get_init():
            pygame.font.init()
    except Exception:
        # Se algo falhar, ainda tentamos criar uma Font padrão abaixo
        pass

    for name in preferred_names:
        try:
            if pygame.font.match_font(name):
                return pygame.font.SysFont(name, size, bold=bold)
        except Exception:
            continue

    # Fallback: fonte interna do pygame
    return pygame.font.Font(None, size)

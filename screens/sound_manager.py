import os
import random
import pygame


class SoundManager:
    def __init__(self, assets_dir="assets"):
        # Inicializa o mixer se necessário
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init()
        except Exception:
            # Falha ao inicializar mixer -> desabilitar áudio graciosamente
            self.available = False
            self.sounds = {}
            return

        self.available = True
        self.assets_dir = assets_dir
        # sons carregados por categoria
        self.sounds = {"skow": [], "fast": [], "alarm": [], "victory": [], "mega": []}
        self._scan_assets()
        # Garantir canais suficientes: 2 canais dedicados (background loop, alarm)
        try:
            pygame.mixer.set_num_channels(max(pygame.mixer.get_num_channels(), 4))
        except Exception:
            pass
        self._bg_channel = pygame.mixer.Channel(0)
        self._alarm_channel = pygame.mixer.Channel(1)
        self._current_bg = None
        # volumes por categoria (0.0 - 1.0)
        self.volumes = {
            "skow": 0.6,
            "fast": 0.8,
            "mega": 1.0,
            "alarm": 1.0,
            "victory": 1.0,
        }

    def _scan_assets(self):
        # Primeiro, tente carregar de subpastas específicas
        if os.path.isdir(self.assets_dir):
            for cat in ("skow", "fast", "alarm", "victory", "mega"):
                sub = os.path.join(self.assets_dir, cat)
                if os.path.isdir(sub):
                    for fn in os.listdir(sub):
                        path = os.path.join(sub, fn)
                        if not os.path.isfile(path):
                            continue
                        try:
                            self.sounds[cat].append(pygame.mixer.Sound(path))
                        except Exception:
                            continue

        # Se alguma categoria ficou vazia, fazer fallback por palavras-chave no assets root
        if any(len(v) == 0 for v in self.sounds.values()):
            for root, _, files in os.walk(self.assets_dir):
                for fn in files:
                    path = os.path.join(root, fn)
                    name_low = fn.lower()
                    try:
                        if ("skow" in name_low or "tick" in name_low or "normal" in name_low) and len(self.sounds["skow"]) == 0:
                            self.sounds["skow"].append(pygame.mixer.Sound(path))
                        if ("fast" in name_low or "warn" in name_low or "25" in name_low) and len(self.sounds["fast"]) == 0:
                            self.sounds["fast"].append(pygame.mixer.Sound(path))
                        if ("alarm" in name_low or "end" in name_low or "timeup" in name_low) and len(self.sounds["alarm"]) == 0:
                            self.sounds["alarm"].append(pygame.mixer.Sound(path))
                        if ("victory" in name_low or "win" in name_low or "vitoria" in name_low) and len(self.sounds["victory"]) == 0:
                            self.sounds["victory"].append(pygame.mixer.Sound(path))
                        if ("mega" in name_low or "10" in name_low or "urgent" in name_low) and len(self.sounds["mega"]) == 0:
                            self.sounds["mega"].append(pygame.mixer.Sound(path))
                        if ("victory" in name_low or "win" in name_low or "vitoria" in name_low) and len(self.sounds["victory"]) == 0:
                            self.sounds["victory"].append(pygame.mixer.Sound(path))
                    except Exception:
                        continue

    def pick_for_game(self):
        """Retorna um dicionário com um Sound para cada tipo (ou None)."""
        if not self.available:
            return {k: None for k in self.sounds}

        chosen = {}
        for k, lst in self.sounds.items():
            chosen[k] = random.choice(lst) if lst else None
        # aplicar volumes aos objetos Sound escolhidos
        for k, snd in chosen.items():
            if snd is not None:
                vol = self.volumes.get(k, 1.0)
                try:
                    snd.set_volume(vol)
                except Exception:
                    pass

        return chosen

    def set_volumes(self, volume_map: dict):
        """Atualiza volumes por categoria. Valores esperados 0.0-1.0 ou escala 0-10.

        Se valores estiverem no intervalo 0-10, serão normalizados para 0.0-1.0.
        """
        for k, v in volume_map.items():
            try:
                vf = float(v)
            except Exception:
                continue
            if vf > 1.5:  # assumir escala 0-10
                vf = max(0.0, min(10.0, vf)) / 10.0
            vf = max(0.0, min(1.0, vf))
            self.volumes[k] = vf

    def start_loop(self, sound_obj, category=None):
        """Para tocar um som em loop no canal de background. Para trocas, este método para o loop atual e inicia o novo."""
        if not self.available or sound_obj is None:
            return
        try:
            # parar bg atual
            try:
                if self._bg_channel.get_busy():
                    self._bg_channel.stop()
            except Exception:
                pass

            self._current_bg = sound_obj
            # ajustar volume do canal se categoria fornecida
            try:
                if category is not None:
                    ch_vol = self.volumes.get(category, 1.0)
                    try:
                        self._bg_channel.set_volume(ch_vol)
                    except Exception:
                        pass
            except Exception:
                pass
            self._bg_channel.play(sound_obj, loops=-1)
        except Exception:
            pass

    def stop_loop(self):
        if not self.available:
            return
        try:
            self._bg_channel.stop()
            self._current_bg = None
        except Exception:
            pass

    def play_alarm(self, sound_obj, maxtime_ms=5000, category=None):
        """Toca o som de alarme uma vez (máximo `maxtime_ms` milissegundos)."""
        if not self.available or sound_obj is None:
            return
        try:
            # parar bg para evitar sobreposição forte
            try:
                self._bg_channel.stop()
            except Exception:
                pass

            # ajustar volume do canal de alarme
            try:
                if category is not None:
                    self._alarm_channel.set_volume(self.volumes.get(category, 1.0))
            except Exception:
                pass

            # Tocar alarme em canal dedicado com maxtime
            self._alarm_channel.play(sound_obj, loops=0, maxtime=maxtime_ms)
        except Exception:
            pass

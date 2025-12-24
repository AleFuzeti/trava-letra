[app]

# Nome do aplicativo
title = Trava-Letra

# Nome do pacote (domínio reverso)
package.name = travaletra
package.domain = com.fuzeti

# Arquivo principal
source.dir = .
source.include_exts = py,png,jpg,kv,atlas

# Versão da aplicação
version = 1.0

# Requisitos do Python - PYGAME SEM KIVY
requirements = python3,pygame==2.1.3,pyjnius,android

# Orientação (landscape recomendado para o jogo)
orientation = landscape

# Tela cheia
fullscreen = 1

# Ícone e splash (opcional - adicione se tiver)
#icon.filename = %(source.dir)s/icon.png
#presplash.filename = %(source.dir)s/presplash.png

# Permissões Android
android.permissions = INTERNET

# API Android (31 é Android 12, compatível com maioria dos dispositivos)
android.api = 31
android.minapi = 21
android.ndk = 25b
android.accept_sdk_license = True

# Arquiteturas (arm64 e arm para cobrir todos os dispositivos)
android.archs = arm64-v8a,armeabi-v7a

# Bootstrap do SDL2 (não pygame - esse é o correto!)
p4a.bootstrap = sdl2

# Manter tela ligada durante o jogo
android.wakelock = True

# Adicionar suporte a multitouch
android.presplash_color = #FFFFFF

[buildozer]

# Log level (0 = erro, 1 = info, 2 = debug)
log_level = 2

# Diretório de build
warn_on_root = 1

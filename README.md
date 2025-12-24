# Trava-Letra

Um jogo de Trava-Letra desenvolvido em Pygame, otimizado para rodar tanto em Desktop quanto em Mobile (Android)!

> ⚡ **Quer começar rápido?** Veja o [INÍCIO RÁPIDO](INICIO_RAPIDO.md)

## 🎮 Como Jogar no Computador

### Instalação

1. Instale o Python 3.8 ou superior
2. Instale as dependências:
```bash
pip install -r requirements.txt
```

### Executar

**Modo Normal:**
```bash
python main.py
```

**Modo Teste Mobile (Desktop):**
```bash
python test_mobile_mode.py
```
ou no Windows:
```bash
test_mobile.bat
```

> 💡 O modo teste mobile simula a resolução mobile (800x480) no desktop para testar antes de gerar o APK.

## 📱 Como Gerar APK para Android

### 🎯 Modo Rápido (Menu Interativo)

```bash
# No WSL, execute o menu interativo
chmod +x menu.sh
./menu.sh
```

O menu oferece todas as opções em um só lugar:
- Gerar APK
- Localizar e copiar APK
- Instalar dependências
- Diagnóstico
- Limpar build
- Ver status e documentação
- Servidor web para transferir APK

### 📋 Modo Manual

### Opção 1: WSL2 (Windows Subsystem for Linux)

```bash
# 1. Instalar Java e dependências
sudo apt-get update
sudo apt-get install -y openjdk-17-jdk git zip unzip autoconf libtool pkg-config zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo5 cmake libffi-dev libssl-dev

# 2. Navegar até o projeto
cd /mnt/c/Users/SEU_USUARIO/Documents/GitHub/Trava-letra

# 3. Executar o script
chmod +x build_android.sh
./build_android.sh
```

**Tempo estimado**: 30-60 minutos na primeira vez

**APK gerado em**: `bin/travaletra-debug-1.0.apk` (ou similar com variações do nome)

⚠️ **IMPORTANTE**: O script pode mostrar "❌ Erro ao gerar APK" no final, MAS se você ver "BUILD SUCCESSFUL" nos logs, o APK foi gerado com sucesso! Ignore a mensagem de erro final.

Para localizar e copiar o APK gerado:
```bash
# No WSL, use o script auxiliar
chmod +x copiar_apk.sh
./copiar_apk.sh
```

Esse script vai:
- Encontrar o APK gerado
- Copiá-lo para `apk_final/travaletra.apk`
- Copiá-lo para sua pasta Downloads do Windows (se disponível)

**Ou manualmente**, procure o APK em:
- `bin/travaletra-debug-1.0.apk`
- `.buildozer/android/platform/build-arm64-v8a_armeabi-v7a/dists/travaletra/build/outputs/apk/debug/travaletra-debug.apk`

### Como Instalar o APK no Celular

Depois de gerar o APK, você precisa transferi-lo para o Android:

#### Opção A: Via USB
1. Conecte o celular no PC via USB
2. Copie o APK para a pasta Downloads do celular
3. No celular, abra o gerenciador de arquivos
4. Navegue até Downloads e toque no APK
5. Permita "Instalar de fontes desconhecidas" se solicitado
6. Instale o app

#### Opção B: Via Google Drive/Dropbox
1. No WSL, use o script para copiar:
```bash
./copiar_apk.sh
```
2. O APK estará em `apk_final/travaletra.apk` e na pasta Downloads
3. Faça upload do APK para o Google Drive ou Dropbox
4. No celular, baixe o APK e instale

#### Opção C: Via Servidor Web Local
1. No WSL, inicie um servidor na pasta do APK:
```bash
cd apk_final
python3 -m http.server 8000
```
2. No celular, acesse: `http://IP_DO_SEU_PC:8000`
3. Baixe o `travaletra.apk` e instale

### Opção 2: Google Colab (Alternativa)

1. Abra o arquivo `GOOGLE_COLAB_APK.ipynb` no Google Colab
2. Siga as instruções do notebook
3. Baixe o APK gerado

Veja o guia completo em: [COMANDOS_WSL.md](COMANDOS_WSL.md)

## 🎯 Regras do Jogo

1. **Tela Inicial**: Clique em "INICIAR" para começar
2. **Seleção de Temas**: 
   - Escolha as categorias e temas que deseja jogar
   - Clique nas setas (▶/▼) para expandir/recolher categorias
   - Use os checkboxes para selecionar temas individuais ou categorias inteiras
3. **Configuração**:
   - Um tema será sorteado aleatoriamente
   - Ajuste o tempo usando os botões (+30s, +10s, -10s, -30s)
   - Clique em "Sortear" para mudar o tema (remove da fila)
   - Clique em "Tema Livre" para digitar um tema personalizado (não remove da fila)
   - Clique em "INICIAR" quando estiver pronto
4. **Jogo**:
   - As letras do alfabeto (sem Y) aparecem na tela
   - Clique nas letras conforme os jogadores falam palavras
   - O timer conta o tempo restante em vermelho
   - Se faltar menos de 10s e alguém clicar uma letra, ganha +1s
5. **Fim do Jogo**:
   - **Vitória**: Se todas as letras forem eliminadas antes do tempo acabar
   - **Derrota**: Se o tempo acabar antes de todas as letras serem eliminadas

## ✨ Recursos

### Desktop
- Interface intuitiva e moderna com Comic Sans MS
- Múltiplas categorias e temas
- Sistema de checkboxes para seleção de temas
- Timer dinâmico com bônus de tempo
- Navegação fluida entre telas
- Controles com mouse e teclado

### Mobile
- ✅ Tela cheia automática
- ✅ Touch screen otimizado
- ✅ Orientação landscape
- ✅ Resolução adaptativa
- ✅ Botões com tamanho adequado para dedos
- ✅ Conversão automática de eventos touch para mouse

## 📦 Estrutura do Projeto

```
Trava-letra/
├── main.py                 # Arquivo principal
├── screens/                # Telas do jogo
│   ├── menu_screen.py     # Tela inicial
│   ├── category_screen.py # Seleção de categorias
│   ├── setup_screen.py    # Configuração do jogo
│   ├── game_screen.py     # Tela de jogo
│   └── result_screen.py   # Tela de resultado
├── requirements.txt        # Dependências Python
├── buildozer.spec         # Configuração Android
├── build_android.sh       # Script de build
├── COMANDOS_WSL.md        # Guia completo WSL
└── README.md              # Este arquivo
```

## 🛠️ Tecnologias

- **Python 3.8+**
- **Pygame 2.5.2** - Engine do jogo
- **Buildozer** - Geração de APK
- **Comic Sans MS** - Fonte do jogo

## 🐛 Problemas Comuns

### Desktop
- **Fonte não encontrada**: O jogo usa Comic Sans MS, disponível por padrão no Windows. No Linux, instale: `sudo apt-get install fonts-liberation`

### Mobile (Build)
- **Java not found**: Instale `openjdk-17-jdk`
- **Build lento**: Normal na primeira vez (30-60 min)
- **Erro de espaço**: Use `buildozer android clean`

### Mobile (APK)
- **App fecha sozinho ao abrir**: 
  - ✅ **CORRIGIDO na versão atual**
  - Problema era a fonte Comic Sans MS (não existe no Android)
  - Agora usa fallback automático para fonte padrão
  - Veja [CORRECAO_FONTE_ANDROID.md](CORRECAO_FONTE_ANDROID.md) para detalhes
  
- **APK não instala**: Habilite "Fontes desconhecidas" nas configurações
- **Desinstale versão antiga** antes de instalar nova versão após correção

Veja mais soluções em: [COMANDOS_WSL.md](COMANDOS_WSL.md)

## 📄 Licença

Projeto pessoal desenvolvido para entretenimento.

## 📚 Documentação Adicional

- [PROXIMOS_PASSOS.md](PROXIMOS_PASSOS.md) - O que fazer após o build ser concluído
- [COMANDOS_WSL.md](COMANDOS_WSL.md) - Guia completo de comandos WSL
- [GOOGLE_COLAB_APK.ipynb](GOOGLE_COLAB_APK.ipynb) - Build alternativo no Google Colab

---

Desenvolvido por @fuzeti_ale 🎮

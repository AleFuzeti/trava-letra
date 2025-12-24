# ⚡ INÍCIO RÁPIDO - TRAVA-LETRA

Guia rápido para você começar em minutos!

## 🖥️ Desktop (2 minutos)

```bash
# 1. Clone o repositório (se ainda não tiver)
git clone https://github.com/SEU_USUARIO/Trava-letra.git
cd Trava-letra

# 2. Instale as dependências
pip install -r requirements.txt

# 3. Execute o jogo
python main.py
```

✅ Pronto! O jogo já deve estar rodando!

## 📱 Android (45-60 minutos na primeira vez)

### Se o APK já foi gerado:

```bash
# No WSL
./copiar_apk.sh
```

- O APK estará em `apk_final/travaletra.apk`
- Transfira para o celular e instale

### Se precisa gerar o APK:

```bash
# No WSL
./menu.sh
```

Escolha a opção 1 (Gerar APK) e aguarde.

**OU** siga o passo a passo completo:

```bash
# 1. Instalar dependências (apenas primeira vez)
./instalar_dependencias.sh

# 2. Gerar APK
./build_android.sh

# 3. Copiar APK para pasta acessível
./copiar_apk.sh

# 4. Transferir para o celular e instalar
```

## 🚨 Problemas Comuns

### "command not found"
```bash
chmod +x *.sh
```

### "python not found"
```bash
# Desktop Windows
python --version  # Deve mostrar Python 3.8+

# WSL
sudo apt-get install python3 python3-pip
```

### "pygame not found"
```bash
pip install pygame
```

### "Java not found" (WSL)
```bash
sudo apt-get install openjdk-17-jdk
```

### Build demora muito
- Normal na primeira vez (30-60 min)
- Próximas vezes: 2-5 min
- Use `buildozer android clean` se algo der errado

## 📂 Estrutura dos Arquivos

```
Trava-letra/
├── main.py              ← Execute este para jogar
├── menu.sh              ← Menu interativo (WSL)
├── build_android.sh     ← Gerar APK
├── copiar_apk.sh        ← Copiar APK
├── requirements.txt     ← Dependências
└── screens/             ← Telas do jogo
```

## 🎮 Como Jogar

1. **Menu** → Clique em "INICIAR"
2. **Seleção** → Escolha os temas (checkboxes)
3. **Config** → Ajuste o tempo e clique em "INICIAR"
4. **Jogo** → Clique nas letras conforme os jogadores falam
5. **Resultado** → Veja se ganhou ou perdeu!

## 📚 Documentação Completa

- **README.md** - Documentação principal (mais detalhada)
- **PROXIMOS_PASSOS.md** - O que fazer após build
- **COMANDOS_WSL.md** - Todos os comandos WSL
- **STATUS.md** - Status do projeto

## 🎯 Menu Interativo (Recomendado)

```bash
./menu.sh
```

Opções disponíveis:
1. 🏗️ Gerar APK
2. 📦 Copiar APK
3. 🔧 Instalar deps
4. 🩺 Diagnóstico
5. 🧹 Limpar build
6. 📊 Ver status
7. 📚 Ver docs
8. 🚀 Próximos passos
9. 🌐 Servidor web

## ⏱️ Tempo Estimado

| Tarefa | Primeira Vez | Próximas Vezes |
|--------|--------------|----------------|
| Instalar deps desktop | 2 min | - |
| Rodar no desktop | 10 seg | 10 seg |
| Instalar deps WSL | 10 min | - |
| Gerar APK | 45-60 min | 2-5 min |
| Copiar APK | 10 seg | 10 seg |
| Transferir para celular | 1-5 min | 1-5 min |
| Instalar no celular | 30 seg | 30 seg |

## 🎨 Temas Disponíveis

**8 categorias**, **40+ temas**:
- Animais (mamíferos, aves, aquáticos, etc)
- Comidas (frutas, verduras, doces, etc)
- Lugares (países, cidades, estados, etc)
- Objetos (casa, escola, eletrônicos, etc)
- E muito mais!

## ✅ Checklist

### Desktop
- [ ] Python 3.8+ instalado
- [ ] Pygame instalado (`pip install pygame`)
- [ ] `python main.py` funcionando

### Android
- [ ] WSL2 instalado e configurado
- [ ] Java 17 instalado (`openjdk-17-jdk`)
- [ ] Buildozer instalado
- [ ] APK gerado com sucesso
- [ ] APK copiado para lugar acessível
- [ ] APK transferido para celular
- [ ] APK instalado e funcionando

## 🆘 Ajuda

Se precisar de ajuda:
1. Leia o **README.md** completo
2. Veja **PROXIMOS_PASSOS.md** se o build já foi concluído
3. Execute `./diagnostico.sh` para ver problemas
4. Verifique **COMANDOS_WSL.md** para comandos específicos

## 🚀 Começar Agora

**Desktop**:
```bash
python main.py
```

**Android (Menu)**:
```bash
./menu.sh
```

**Android (Direto)**:
```bash
./build_android.sh
./copiar_apk.sh
```

---

🎮 **Boa diversão!**

Desenvolvido por @fuzeti_ale

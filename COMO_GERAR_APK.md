# 📱 Como Gerar APK do Trava-Letra

## Opção 1: Usando Buildozer (Recomendado - Linux/WSL)

### Pré-requisitos
- Sistema Linux ou WSL2 no Windows
- Python 3.8+
- Java JDK 8 ou 11

### Passos:

#### 1. Instalar WSL2 (se estiver no Windows)
```bash
# No PowerShell como administrador
wsl --install
# Reinicie o computador
```

#### 2. Dentro do WSL/Linux, instalar dependências
```bash
sudo apt update
sudo apt install -y python3-pip git zip unzip openjdk-11-jdk autoconf libtool pkg-config zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo5 cmake libffi-dev libssl-dev
```

#### 3. Instalar Buildozer
```bash
pip3 install --user buildozer
pip3 install --user cython
```

#### 4. Configurar Android SDK
```bash
# Buildozer vai baixar automaticamente na primeira execução
```

#### 5. Navegar até a pasta do projeto
```bash
cd /mnt/c/Users/rhcas/Documents/GitHub/Trava-letra
```

#### 6. Gerar o APK
```bash
# Primeira vez (demora bastante - 30-60 min)
buildozer android debug

# Nas próximas vezes
buildozer android debug
```

#### 7. O APK estará em:
```
bin/travaletra-1.0-debug.apk
```

#### 8. Transferir para o celular
```bash
# Via USB (com ADB instalado)
adb install bin/travaletra-1.0-debug.apk

# Ou copie o arquivo .apk para o celular e instale manualmente
```

---

## Opção 2: Usando Serviços Online (Mais Fácil)

### A) **Replit** (Grátis e simples)
1. Crie conta no https://replit.com
2. Crie novo Repl Python
3. Faça upload dos arquivos
4. Use o terminal para instalar buildozer
5. Execute o build

### B) **Google Colab** (Grátis)
```python
# Execute em células separadas:

# 1. Instalar dependências
!apt-get update
!apt-get install -y openjdk-11-jdk
!pip install buildozer cython

# 2. Fazer upload dos arquivos do projeto
from google.colab import files
# Upload manual ou clone do GitHub

# 3. Build
!buildozer android debug

# 4. Download do APK
from google.colab import files
files.download('bin/travaletra-1.0-debug.apk')
```

---

## Opção 3: Usar Pygame Subset for Android (P4A) - Alternativa

### Passos:
```bash
# Instalar python-for-android
pip install python-for-android

# Criar o APK
p4a apk --private . --package=com.fuzeti.travaletra --name "Trava-Letra" --version 1.0 --bootstrap=pygame --requirements=pygame --permission INTERNET
```

---

## ⚠️ Importante: Limitações do Pygame no Android

Pygame no Android tem algumas limitações:
- Performance pode ser menor que nativo
- Alguns recursos podem não funcionar perfeitamente
- Tamanho do APK será grande (30-80 MB)

### Ajustes recomendados para Android:

1. **Detectar tela touch** no lugar de mouse
2. **Ajustar resolução** para telas menores
3. **Botões maiores** para touch
4. **Orientação landscape** ou portrait fixa

---

## 🚀 Alternativa: Converter para Kivy (Melhor para Mobile)

Se você quiser uma performance melhor no celular, considere reescrever usando **Kivy** em vez de Pygame. Kivy é feito especificamente para mobile e funciona muito melhor.

---

## 📦 Forma Mais Rápida (Para Testar)

Use o **Pygame Web** com **Pygbag**:
```bash
pip install pygbag
pygbag main.py

# Acesse pelo navegador do celular
# Não é APK mas funciona no celular
```

---

## 🆘 Problemas Comuns

### "Buildozer não funciona no Windows"
- Use WSL2 ou uma máquina virtual Linux

### "Build muito lento"
- Normal na primeira vez (baixa Android SDK/NDK)
- Próximas builds são mais rápidas

### "APK não instala"
- Ative "Fontes Desconhecidas" nas configurações do Android
- Verifique se não está bloqueando instalações

### "App fecha ao abrir"
- Verifique logs com `adb logcat`
- Pode ser falta de permissões ou bibliotecas

---

## 📖 Recursos Úteis

- Documentação Buildozer: https://buildozer.readthedocs.io/
- Python-for-Android: https://python-for-android.readthedocs.io/
- Pygame no Android: https://github.com/pygame/pygame/wiki/Android

---

**Dica**: Se você só quer testar no celular rapidamente, use a opção do Google Colab ou hospede em um servidor e acesse pelo navegador do celular.

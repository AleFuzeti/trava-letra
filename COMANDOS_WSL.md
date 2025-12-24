# 🚀 COMANDOS PARA GERAR APK NO WSL

## Execute estes comandos no terminal WSL (Ubuntu):

```bash
# 1. Navegar até a pasta do projeto
cd /mnt/c/Users/rhcas/Documents/GitHub/Trava-letra

# 2. Instalar Java (IMPORTANTE!)
sudo apt-get update
sudo apt-get install -y openjdk-17-jdk

# 3. Verificar se Java foi instalado
java -version
javac -version

# 4. Instalar outras dependências necessárias
sudo apt-get install -y git zip unzip autoconf libtool pkg-config zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo5 cmake libffi-dev libssl-dev

# 5. Dar permissão ao script
chmod +x build_android.sh

# 6. Executar o script de build
./build_android.sh

# OU executar buildozer diretamente com logs verbosos:
buildozer -v android debug
```

---

## ⏳ Tempo Estimado:
- **Primeira vez**: 30-60 minutos (baixa Android SDK/NDK)
- **Próximas vezes**: 5-10 minutos

---

## 📦 Após o Build:

```bash
# Copiar APK para o Desktop do Windows
cp bin/travaletra-1.0-debug.apk /mnt/c/Users/rhcas/Desktop/

# Ou instalar direto via ADB (celular conectado)
adb install bin/travaletra-1.0-debug.apk
```

---

## 🐛 Resolver Erros Comuns:

### Erro: "Java compiler (javac) not found"
```bash
sudo apt-get install -y openjdk-17-jdk
export JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64
export PATH=$PATH:$JAVA_HOME/bin
```

### Erro: "FileNotFoundError: python-for-android"
```bash
buildozer android clean
rm -rf .buildozer
buildozer -v android debug
```

### Erro: "No space left on device"
```bash
# Limpar cache do buildozer
rm -rf ~/.buildozer/android/platform
buildozer android clean
```

### Build muito lento ou travado
```bash
# Ctrl+C para cancelar
# Tentar novamente com cache limpo
buildozer android clean
buildozer -v android debug
```

---

## 📱 Instalar no Celular:

### Método 1: Manual (Mais Fácil)
1. Copie o arquivo `travaletra-1.0-debug.apk` para o celular
2. No celular: Configurações > Segurança > Fontes Desconhecidas (ativar)
3. Abra o APK com o gerenciador de arquivos
4. Clique em "Instalar"

### Método 2: Via ADB
```bash
# Instalar ADB no WSL
sudo apt-get install -y adb

# Conectar celular via USB (ativar Depuração USB no celular)
adb devices

# Instalar APK
adb install bin/travaletra-1.0-debug.apk
```

---

## 🎮 Testar o Jogo:

Após instalar, o ícone "Trava-Letra" aparecerá no menu de aplicativos do celular.

**Funcionalidades Mobile:**
- ✅ Touch screen funcionando (sem need de mouse)
- ✅ Tela cheia automática
- ✅ Orientação landscape
- ✅ Resolução adaptativa
- ✅ Fonte Comic Sans MS

---

## 💡 Dicas:

- **Performance**: O jogo pode demorar alguns segundos para abrir na primeira vez
- **Rotação**: Mantenha o celular em modo landscape (horizontal)
- **Bateria**: O jogo não consome muita bateria
- **Armazenamento**: APK tem ~30-50 MB

---

## 🔄 Atualizar o Jogo:

Se fizer mudanças no código:

```bash
# 1. Fazer as alterações
# 2. Rebuild rápido
buildozer android debug

# 3. Reinstalar (substitui a versão antiga)
adb install -r bin/travaletra-1.0-debug.apk
```

---

## 🆘 Suporte:

Se tiver problemas:
1. Leia os logs do buildozer com atenção
2. Tente limpar o cache: `buildozer android clean`
3. Verifique se todas as dependências estão instaladas
4. Em último caso, delete `.buildozer` e tente novamente

---

**Boa sorte! 🎉**

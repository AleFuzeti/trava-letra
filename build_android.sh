#!/bin/bash
# Script para gerar APK do Trava-Letra no Linux/WSL

echo "🎮 Instalando dependências e gerando APK do Trava-Letra..."
echo ""

# Instalar dependências do sistema
echo "📦 Instalando dependências do sistema..."
sudo apt-get update
sudo apt-get install -y git zip unzip openjdk-17-jdk autoconf libtool pkg-config zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo5 cmake libffi-dev libssl-dev

# Verificar se buildozer está instalado
if ! command -v buildozer &> /dev/null
then
    echo "📦 Instalando Buildozer..."
    pip3 install --user buildozer cython
fi

# Adicionar ao PATH se necessário
export PATH=$PATH:~/.local/bin

# Limpar builds anteriores (opcional)
echo ""
read -p "Deseja limpar builds anteriores? (s/n) " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Ss]$ ]]
then
    echo "🧹 Limpando builds anteriores..."
    buildozer android clean || echo "Nada para limpar"
fi

# Gerar APK
echo ""
echo "📦 Gerando APK (isso vai demorar 30-60 minutos na primeira vez)..."
echo "⏳ Vá tomar um café... ☕"
echo ""
buildozer -v android debug

# Verificar se foi gerado
if [ -f "bin/travaletra-1.0-debug.apk" ]; then
    echo ""
    echo "✅ APK gerado com sucesso!"
    echo "📁 Localização: bin/travaletra-1.0-debug.apk"
    echo ""
    echo "📱 Para instalar no celular:"
    echo "1. Copie o arquivo para o celular:"
    echo "   cp bin/travaletra-1.0-debug.apk /mnt/c/Users/$(whoami)/Desktop/"
    echo ""
    echo "2. No celular:"
    echo "   - Ative 'Fontes Desconhecidas' nas configurações"
    echo "   - Abra o arquivo .apk"
    echo "   - Clique em 'Instalar'"
    echo ""
    echo "3. Ou via ADB (se tiver conectado):"
    echo "   adb install bin/travaletra-1.0-debug.apk"
else
    echo ""
    echo "❌ Erro ao gerar APK. Verifique os logs acima."
    echo "💡 Dica: Execute novamente, pode ser um erro temporário."
fi

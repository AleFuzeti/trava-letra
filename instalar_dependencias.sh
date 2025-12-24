#!/bin/bash
# ⚡ COPIE E COLE ESTES COMANDOS NO WSL ⚡

echo "🔧 Instalando Java..."
sudo apt-get update
sudo apt-get install -y openjdk-17-jdk

echo ""
echo "📦 Instalando outras dependências..."
sudo apt-get install -y git zip unzip autoconf libtool pkg-config zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo5 cmake libffi-dev libssl-dev

echo ""
echo "✅ Dependências instaladas!"
echo ""
echo "🚀 Agora execute:"
echo "   ./build_android.sh"

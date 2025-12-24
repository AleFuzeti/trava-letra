#!/bin/bash

echo ""
echo "╔══════════════════════════════════════════════════════════════╗"
echo "║        🔧 GERANDO NOVO APK (Correção de Fonte)  🔧         ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo ""
echo "📝 Correção aplicada: Fonte Comic Sans MS → Fonte padrão Android"
echo ""
echo "⏳ Isso vai demorar menos tempo que o build inicial (2-5 min)"
echo ""

# Perguntar se quer limpar build anterior
read -p "🧹 Limpar build anterior? (s/N): " limpar
if [ "$limpar" = "s" ] || [ "$limpar" = "S" ]; then
    echo ""
    echo "🧹 Limpando build anterior..."
    buildozer android clean
    echo "✅ Build anterior limpo!"
    echo ""
fi

echo "🏗️  Gerando novo APK..."
echo ""

# Executar build
buildozer android debug

# Verificar se build foi bem-sucedido
if [ $? -eq 0 ]; then
    echo ""
    echo "╔══════════════════════════════════════════════════════════════╗"
    echo "║              ✅ APK GERADO COM SUCESSO! ✅                  ║"
    echo "╚══════════════════════════════════════════════════════════════╝"
    echo ""
    echo "📦 Localizando APK..."
    
    # Copiar APK
    ./copiar_apk.sh
    
    echo ""
    echo "🎯 PRÓXIMOS PASSOS:"
    echo ""
    echo "   1. 📱 Desinstale a versão antiga do celular"
    echo "   2. 📂 Transfira o novo APK (apk_final/travaletra.apk)"
    echo "   3. 🔧 Instale o novo APK"
    echo "   4. 🧪 Teste e verifique se não fecha mais!"
    echo ""
    echo "╔══════════════════════════════════════════════════════════════╗"
    echo "║                   🎮 BOA SORTE! 🎮                          ║"
    echo "╚══════════════════════════════════════════════════════════════╝"
    echo ""
else
    echo ""
    echo "╔══════════════════════════════════════════════════════════════╗"
    echo "║              ❌ ERRO NO BUILD ❌                            ║"
    echo "╚══════════════════════════════════════════════════════════════╝"
    echo ""
    echo "💡 Tente:"
    echo "   1. buildozer android clean"
    echo "   2. ./rebuild_apk.sh"
    echo ""
fi

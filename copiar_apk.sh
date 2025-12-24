#!/bin/bash

# Script para localizar e copiar o APK gerado para uma pasta mais acessível

echo "🔍 Procurando APK gerado..."
echo ""

# Encontra todos os APKs
APKS=$(find .buildozer bin -name "*.apk" 2>/dev/null)

if [ -z "$APKS" ]; then
    echo "❌ Nenhum APK encontrado!"
    echo ""
    echo "Certifique-se de que o build foi executado com sucesso."
    echo "Execute: ./build_android.sh"
    exit 1
fi

echo "✅ APKs encontrados:"
echo "$APKS"
echo ""

# Pega o APK mais recente
LATEST_APK=$(echo "$APKS" | head -n 1)

echo "📦 APK mais recente: $LATEST_APK"
echo ""

# Cria pasta de saída se não existir
mkdir -p apk_final

# Copia o APK para pasta acessível
cp "$LATEST_APK" apk_final/travaletra.apk

echo "✅ APK copiado para: apk_final/travaletra.apk"
echo ""

# Copia também para pasta Downloads do Windows (ajuste o caminho se necessário)
WINDOWS_USER=$(whoami)
DOWNLOADS_PATH="/mnt/c/Users/$WINDOWS_USER/Downloads"

if [ -d "$DOWNLOADS_PATH" ]; then
    cp "$LATEST_APK" "$DOWNLOADS_PATH/travaletra.apk"
    echo "✅ APK também copiado para: $DOWNLOADS_PATH/travaletra.apk"
    echo ""
fi

echo "📱 Agora você pode:"
echo "   1. Transferir o APK para o celular via USB"
echo "   2. Enviar por WhatsApp/Telegram/Email"
echo "   3. Fazer upload para Google Drive"
echo ""
echo "🎮 Boa diversão!"

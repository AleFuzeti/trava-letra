#!/bin/bash

# Menu Interativo Trava-Letra
# Script principal para facilitar todas as operações

clear
echo "╔══════════════════════════════════════════════════════════════╗"
echo "║              🎮 TRAVA-LETRA - MENU PRINCIPAL 🎮              ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo ""

# Função para pausar
pause() {
    echo ""
    read -p "Pressione ENTER para continuar..."
    clear
}

# Menu principal
while true; do
    echo "╔══════════════════════════════════════════════════════════════╗"
    echo "║                     ESCOLHA UMA OPÇÃO:                       ║"
    echo "╠══════════════════════════════════════════════════════════════╣"
    echo "║  1. 🏗️  Gerar APK (Build Android)                            ║"
    echo "║  2. 📦  Localizar e Copiar APK                               ║"
    echo "║  3. 🔧  Instalar Dependências                                ║"
    echo "║  4. 🩺  Diagnóstico do Sistema                               ║"
    echo "║  5. 🧹  Limpar Build Anterior                                ║"
    echo "║  6. 📊  Ver Status do Projeto                                ║"
    echo "║  7. 📚  Ver Documentação                                     ║"
    echo "║  8. 🚀  Próximos Passos                                      ║"
    echo "║  9. 🌐  Iniciar Servidor Web (transferir APK)                ║"
    echo "║  0. 🚪  Sair                                                 ║"
    echo "╚══════════════════════════════════════════════════════════════╝"
    echo ""
    read -p "Digite o número da opção: " opcao
    
    case $opcao in
        1)
            clear
            echo "🏗️  Gerando APK..."
            echo ""
            chmod +x build_android.sh
            ./build_android.sh
            pause
            ;;
        2)
            clear
            echo "📦  Localizando e copiando APK..."
            echo ""
            chmod +x copiar_apk.sh
            ./copiar_apk.sh
            pause
            ;;
        3)
            clear
            echo "🔧  Instalando dependências..."
            echo ""
            chmod +x instalar_dependencias.sh
            ./instalar_dependencias.sh
            pause
            ;;
        4)
            clear
            echo "🩺  Executando diagnóstico..."
            echo ""
            chmod +x diagnostico.sh
            ./diagnostico.sh
            pause
            ;;
        5)
            clear
            echo "🧹  Limpando build anterior..."
            echo ""
            if [ -d ".buildozer" ]; then
                buildozer android clean
                echo "✅ Build anterior limpo!"
            else
                echo "⚠️  Nenhum build anterior encontrado."
            fi
            pause
            ;;
        6)
            clear
            if [ -f "STATUS.md" ]; then
                cat STATUS.md
            else
                echo "❌ Arquivo STATUS.md não encontrado."
            fi
            pause
            ;;
        7)
            clear
            echo "📚  Documentação disponível:"
            echo ""
            echo "   - README.md               (Documentação principal)"
            echo "   - COMANDOS_WSL.md         (Guia de comandos WSL)"
            echo "   - PROXIMOS_PASSOS.md      (Próximos passos após build)"
            echo "   - STATUS.md               (Status do projeto)"
            echo "   - GOOGLE_COLAB_APK.ipynb  (Build alternativo)"
            echo ""
            read -p "Digite o nome do arquivo para visualizar (ou ENTER para voltar): " doc
            if [ -n "$doc" ] && [ -f "$doc" ]; then
                clear
                cat "$doc"
                pause
            fi
            ;;
        8)
            clear
            if [ -f "PROXIMOS_PASSOS.md" ]; then
                cat PROXIMOS_PASSOS.md
            else
                echo "❌ Arquivo PROXIMOS_PASSOS.md não encontrado."
            fi
            pause
            ;;
        9)
            clear
            echo "🌐  Iniciando servidor web..."
            echo ""
            
            # Verifica se o APK existe
            if [ -d "apk_final" ] && [ -f "apk_final/travaletra.apk" ]; then
                echo "✅ APK encontrado em apk_final/"
                echo ""
                echo "📡 Servidor iniciado!"
                echo ""
                echo "No seu celular, acesse:"
                echo "   http://$(hostname -I | awk '{print $1}'):8000"
                echo ""
                echo "Depois baixe o arquivo 'travaletra.apk'"
                echo ""
                echo "Pressione Ctrl+C para parar o servidor"
                echo ""
                cd apk_final
                python3 -m http.server 8000
                cd ..
            else
                echo "❌ APK não encontrado!"
                echo ""
                echo "Execute a opção 2 (Localizar e Copiar APK) primeiro."
            fi
            pause
            ;;
        0)
            clear
            echo "👋 Até logo!"
            echo ""
            echo "🎮 Divirta-se jogando Trava-Letra!"
            echo ""
            exit 0
            ;;
        *)
            clear
            echo "❌ Opção inválida! Digite um número de 0 a 9."
            pause
            ;;
    esac
done

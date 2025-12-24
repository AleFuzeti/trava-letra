#!/bin/bash
# Script de diagnóstico para verificar problemas antes do build

echo "🔍 DIAGNÓSTICO DO AMBIENTE"
echo "=========================="
echo ""

echo "1️⃣ Verificando Python..."
if command -v python3 &> /dev/null; then
    python3 --version
    echo "✅ Python instalado"
else
    echo "❌ Python não encontrado"
fi
echo ""

echo "2️⃣ Verificando Java..."
if command -v java &> /dev/null; then
    java -version
    echo "✅ Java instalado"
else
    echo "❌ Java não encontrado - INSTALE: sudo apt-get install openjdk-17-jdk"
fi
echo ""

echo "3️⃣ Verificando javac (Java Compiler)..."
if command -v javac &> /dev/null; then
    javac -version
    echo "✅ Java Compiler instalado"
else
    echo "❌ Java Compiler não encontrado - INSTALE: sudo apt-get install openjdk-17-jdk"
fi
echo ""

echo "4️⃣ Verificando Git..."
if command -v git &> /dev/null; then
    git --version
    echo "✅ Git instalado"
else
    echo "❌ Git não encontrado"
fi
echo ""

echo "5️⃣ Verificando Buildozer..."
if command -v buildozer &> /dev/null; then
    buildozer --version
    echo "✅ Buildozer instalado"
else
    echo "❌ Buildozer não encontrado - INSTALE: pip3 install --user buildozer"
fi
echo ""

echo "6️⃣ Verificando Cython..."
if command -v cython &> /dev/null; then
    cython --version
    echo "✅ Cython instalado"
else
    echo "❌ Cython não encontrado - INSTALE: pip3 install --user cython"
fi
echo ""

echo "7️⃣ Verificando espaço em disco..."
df -h . | tail -1
echo ""

echo "8️⃣ Verificando variáveis de ambiente..."
echo "JAVA_HOME: ${JAVA_HOME:-'não definido'}"
echo "PATH contém .local/bin: $(echo $PATH | grep -q '.local/bin' && echo 'Sim' || echo 'Não')"
echo ""

echo "9️⃣ Verificando arquivos do projeto..."
if [ -f "main.py" ]; then
    echo "✅ main.py encontrado"
else
    echo "❌ main.py não encontrado - você está na pasta certa?"
fi

if [ -f "buildozer.spec" ]; then
    echo "✅ buildozer.spec encontrado"
else
    echo "❌ buildozer.spec não encontrado"
fi
echo ""

echo "🔟 Verificando permissões WSL..."
if [ -w "." ]; then
    echo "✅ Permissão de escrita OK"
else
    echo "❌ Sem permissão de escrita"
fi
echo ""

echo "=========================="
echo "📋 RESUMO:"
echo "=========================="
echo ""

# Verificar se tudo está OK
TUDO_OK=true

if ! command -v java &> /dev/null || ! command -v javac &> /dev/null; then
    echo "❌ JAVA precisa ser instalado!"
    echo "   Comando: sudo apt-get install -y openjdk-17-jdk"
    TUDO_OK=false
fi

if ! command -v buildozer &> /dev/null; then
    echo "❌ BUILDOZER precisa ser instalado!"
    echo "   Comando: pip3 install --user buildozer cython"
    TUDO_OK=false
fi

if $TUDO_OK; then
    echo "✅ Tudo pronto para o build!"
    echo ""
    echo "Execute: ./build_android.sh"
else
    echo ""
    echo "⚠️  Corrija os problemas acima antes de fazer o build"
fi

echo ""

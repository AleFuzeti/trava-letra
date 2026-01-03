# Como Gerar o APK do Trava Letra

## Pré-requisitos

Você precisa ter instalado:
1. ✅ Node.js (já instalado)
2. ✅ Java JDK (já instalado - versão 21)
3. ❌ Android SDK ou Android Studio (precisa instalar)

## Opção 1: Instalar Android Studio (Recomendado)

1. **Baixar Android Studio**: https://developer.android.com/studio
2. **Instalar** seguindo as instruções padrão
3. **Ao abrir pela primeira vez**, aceite instalar o Android SDK
4. **Configurar variáveis de ambiente**:
   - `ANDROID_HOME`: Caminho para o SDK (geralmente `C:\Users\seu_usuario\AppData\Local\Android\Sdk`)
   - Adicionar ao PATH: `%ANDROID_HOME%\platform-tools` e `%ANDROID_HOME%\tools`

5. **Depois de instalar, execute**:
```powershell
cd c:\Users\rhcas\Documents\git2\Trava-letra\react_app
npx cap open android
```

6. **No Android Studio**:
   - Build → Build Bundle(s) / APK(s) → Build APK(s)
   - Aguarde o build terminar
   - Clique em "locate" para encontrar o APK

## Opção 2: Instalar apenas o Android SDK (Command Line Tools)

1. **Baixar Android Command Line Tools**: https://developer.android.com/studio#command-tools
2. **Extrair** para `C:\Android\cmdline-tools\latest`
3. **Configurar variáveis de ambiente**:
   ```powershell
   [System.Environment]::SetEnvironmentVariable('ANDROID_HOME', 'C:\Android', 'User')
   [System.Environment]::SetEnvironmentVariable('PATH', $env:PATH + ';C:\Android\platform-tools;C:\Android\cmdline-tools\latest\bin', 'User')
   ```
4. **Instalar SDK necessários**:
   ```powershell
   sdkmanager "platform-tools" "platforms;android-33" "build-tools;33.0.0"
   ```
5. **Aceitar as licenças**:
   ```powershell
   sdkmanager --licenses
   ```

6. **Gerar o APK**:
   ```powershell
   cd c:\Users\rhcas\Documents\git2\Trava-letra\react_app\android
   $env:JAVA_HOME = "C:\Program Files\Java\jdk-21"
   .\gradlew.bat assembleDebug
   ```

## Localização do APK

Após o build, o APK estará em:
```
c:\Users\rhcas\Documents\git2\Trava-letra\react_app\android\app\build\outputs\apk\debug\app-debug.apk
```

## Como atualizar o app após mudanças no código

Sempre que fizer mudanças no código React:

```powershell
cd c:\Users\rhcas\Documents\git2\Trava-letra\react_app

# 1. Build do projeto React
npm run build

# 2. Sincronizar com Android
npx cap sync

# 3. Gerar novo APK (via Android Studio ou linha de comando)
```

## Observações

- O APK gerado com `assembleDebug` é apenas para testes
- Para publicar na Play Store, use `assembleRelease` e assine o APK
- O ícone personalizado já está configurado em `resources/icon.png`
- Telas de splash também foram geradas automaticamente


## gerar novamente
```powershell
cd c:\Users\rhcas\Documents\git2\Trava-letra\react_app
npm run build
npx cap sync
cd android
$env:ANDROID_HOME = "C:\Android\Sdk"; $env:JAVA_HOME = "C:\Program Files\Java\jdk-21"; .\gradlew.bat assembleDebug
```
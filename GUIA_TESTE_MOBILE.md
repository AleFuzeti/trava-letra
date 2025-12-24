# 🧪 GUIA DE TESTE MOBILE (Desktop)

Como testar a versão mobile do Trava-Letra no seu computador.

---

## 🚀 INÍCIO RÁPIDO

```bash
# Execute o modo de teste mobile
python test_mobile_mode.py
```

**OU use o modo normal (desktop)**:
```bash
python main.py
```

---

## 📋 O QUE TESTAR

### 1. Tela de Menu
- [ ] Botão "INICIAR" é clicável e responsivo
- [ ] Título está visível e legível
- [ ] Layout está centralizado

### 2. Tela de Seleção de Temas
- [ ] Categorias são clicáveis (▶/▼)
- [ ] Checkboxes funcionam corretamente
- [ ] É possível selecionar múltiplos temas
- [ ] Botão "JOGAR" fica habilitado quando temas são selecionados
- [ ] Botão "VOLTAR" funciona
- [ ] Lista de temas é legível

### 3. Tela de Configuração
- [ ] Tema sorteado é exibido claramente
- [ ] Botões de ajuste de tempo (+30s, +10s, -10s, -30s) funcionam
- [ ] Tempo atualiza corretamente
- [ ] Botão "Sortear" funciona e muda o tema
- [ ] Botão "Tema Livre" abre input de texto
- [ ] Input de tema livre aceita texto
- [ ] Botão "INICIAR" funciona
- [ ] Botão "VOLTAR" funciona

### 4. Tela de Jogo
- [ ] Tema é exibido no topo
- [ ] Timer aparece e conta regressivamente
- [ ] Letras estão visíveis e organizadas
- [ ] Letras são clicáveis
- [ ] Letras desaparecem quando clicadas
- [ ] Bônus de tempo funciona (<10s = +1s)
- [ ] Timer fica vermelho quando < 10s
- [ ] Jogo termina quando tempo acaba
- [ ] Jogo termina quando todas letras são eliminadas

### 5. Tela de Resultado
- [ ] Mensagem de vitória/derrota é clara
- [ ] Estatísticas são exibidas (tempo, letras)
- [ ] Botão "MENU" funciona
- [ ] Botão "JOGAR NOVAMENTE" funciona

---

## 🎯 PONTOS DE ATENÇÃO (MOBILE)

### Tamanho dos Botões
- Botões devem ser grandes o suficiente para dedos (mínimo 50x50px)
- Espaçamento adequado entre botões

### Texto
- Fonte legível em tela pequena
- Tamanho de fonte adequado
- Contraste suficiente

### Layout
- Elementos não devem ficar cortados
- Tudo deve caber na resolução 800x480
- Margens adequadas

### Touch/Clique
- Resposta imediata ao clique
- Feedback visual quando clicado
- Área clicável generosa

---

## 📊 RESOLUÇÕES PARA TESTAR

### Resolução Principal (implementada)
- **800x480** - Landscape padrão mobile

### Outras resoluções para considerar (futuro)
- 854x480 - Alguns Androids
- 960x540 - HD
- 1280x720 - HD
- 1920x1080 - Full HD (tablets)

---

## 🔍 COMO TESTAR CADA ASPECTO

### 1. Teste de Navegação Completa
```
Menu → Seleção → Configuração → Jogo → Resultado → Menu
```
- Tudo deve fluir naturalmente
- Sem travamentos
- Botão voltar sempre funciona

### 2. Teste de Touch (Mouse)
- Clique em todos os botões
- Clique nas letras
- Clique nos checkboxes
- Clique nas categorias expansíveis
- Verifique se não há áreas "mortas"

### 3. Teste de Gameplay
```
1. Selecione 5-10 temas
2. Configure tempo para 30s
3. Jogue até o fim
4. Verifique vitória/derrota
5. Jogue novamente
```

### 4. Teste de Tema Livre
```
1. Na tela de configuração, clique em "Tema Livre"
2. Digite um tema personalizado
3. Confirme
4. Jogue com esse tema
```

### 5. Teste de Bônus de Tempo
```
1. Configure tempo baixo (20s)
2. Deixe chegar a <10s
3. Clique em uma letra
4. Verifique se ganhou +1s
```

---

## 📝 ANOTANDO MELHORIAS

Use o arquivo **MELHORIAS_MOBILE.md** para anotar:

### Para cada problema encontrado:
1. **Descrição clara** do problema
2. **Tela onde ocorre**
3. **Como reproduzir**
4. **Solução sugerida**
5. **Prioridade** (Alta/Média/Baixa)

### Exemplo:
```markdown
### Problema: Botão de iniciar muito pequeno
- **Tela**: Menu
- **Reproduzir**: Abrir o jogo
- **Solução**: Aumentar botão de 200x60 para 300x80
- **Prioridade**: Alta
```

---

## 🎨 ASPECTOS VISUAIS A OBSERVAR

### Cores
- [ ] Contraste adequado
- [ ] Cores agradáveis
- [ ] Legibilidade em todas as telas

### Fonte
- [ ] Comic Sans MS carregando corretamente
- [ ] Tamanho legível (não muito pequeno)
- [ ] Alinhamento correto

### Espaçamento
- [ ] Margens adequadas
- [ ] Elementos não colados uns nos outros
- [ ] Tudo visível sem scroll

### Animações
- [ ] Transições suaves (se houver)
- [ ] Feedback visual ao clicar
- [ ] Timer atualiza suavemente

---

## 🔧 FERRAMENTAS DE TESTE

### Durante o Teste
1. **Terminal aberto** - Ver prints de debug
2. **Arquivo MELHORIAS_MOBILE.md aberto** - Anotar problemas
3. **Screenshot tool** - Capturar problemas visuais (Windows + Shift + S)

### Após o Teste
1. Revisar anotações
2. Priorizar correções
3. Implementar melhorias
4. Testar novamente

---

## 🎯 CHECKLIST DE TESTE COMPLETO

### Preparação
- [ ] `test_mobile_mode.py` executando
- [ ] Arquivo MELHORIAS_MOBILE.md aberto
- [ ] Papel/caneta para notas rápidas (opcional)

### Teste Básico (5-10 minutos)
- [ ] Abrir jogo
- [ ] Navegar por todas as telas
- [ ] Jogar uma partida completa
- [ ] Testar vitória e derrota

### Teste Detalhado (20-30 minutos)
- [ ] Testar todos os botões em todas as telas
- [ ] Testar seleção de todos os temas
- [ ] Testar todas as categorias
- [ ] Testar tema livre
- [ ] Testar diferentes tempos
- [ ] Testar bônus de tempo
- [ ] Testar botões de voltar

### Teste de Stress (10 minutos)
- [ ] Selecionar muitos temas (30+)
- [ ] Jogar múltiplas partidas seguidas
- [ ] Clicar rápido nas letras
- [ ] Testar tempo muito baixo (10s)
- [ ] Testar tempo muito alto (300s)

---

## 📊 MÉTRICAS DE SUCESSO

### Interface
- ✅ Todos os elementos visíveis
- ✅ Nada cortado ou sobreposto
- ✅ Texto legível em todas as telas

### Funcionalidade
- ✅ Todos os botões funcionam
- ✅ Navegação flui naturalmente
- ✅ Sem bugs ou travamentos

### UX (Experiência)
- ✅ Fácil de usar
- ✅ Intuitivo
- ✅ Responsivo (cliques funcionam imediatamente)

---

## 🚀 APÓS O TESTE

### 1. Revisar MELHORIAS_MOBILE.md
- Ler todas as anotações
- Priorizar correções

### 2. Implementar Correções
- Começar pelas de alta prioridade
- Testar cada correção

### 3. Teste de Regressão
- Testar tudo novamente
- Garantir que correções não quebraram nada

### 4. Gerar Novo APK
```bash
./build_android.sh
./copiar_apk.sh
```

### 5. Teste em Android Real
- Instalar APK no celular
- Testar com touch real
- Anotar novos problemas (se houver)

---

## 💡 DICAS

1. **Não corrija durante o teste** - Apenas anote os problemas
2. **Seja específico** - "Botão pequeno" vs "Botão tem 40x30, deveria ter 60x40"
3. **Priorize** - Nem tudo precisa ser corrigido imediatamente
4. **Screenshots ajudam** - Capture problemas visuais
5. **Teste várias vezes** - Alguns bugs são intermitentes

---

## 📞 SUPORTE

Se encontrar problemas técnicos durante o teste:
1. Verifique o terminal para erros
2. Consulte README.md
3. Execute `./diagnostico.sh` (em WSL)

---

**Bom teste!** 🧪🎮

Lembre-se: o objetivo é encontrar problemas **antes** de testar no celular real!

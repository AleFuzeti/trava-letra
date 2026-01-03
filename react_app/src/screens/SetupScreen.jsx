import React, { useState, useEffect } from 'react'

function pickRandom(themes, usedThemes) {
  if (!themes || themes.length === 0) return 'Nenhum'
  
  // Filtra temas já usados
  const availableThemes = themes.filter(t => !usedThemes.includes(t))
  
  if (availableThemes.length === 0) {
    // Se todos foram usados, usa qualquer um
    return themes[Math.floor(Math.random() * themes.length)]
  }
  
  return availableThemes[Math.floor(Math.random() * availableThemes.length)]
}

export default function SetupScreen({ themes, usedThemes = [], onBack, onStartGame }) {
  const [time, setTime] = useState(60)
  const [theme, setTheme] = useState(() => pickRandom(themes, usedThemes))
  const [free, setFree] = useState(false)
  const [freeText, setFreeText] = useState('')

  // Atualiza tema quando usedThemes muda
  useEffect(() => {
    if (!free) {
      setTheme(pickRandom(themes, usedThemes))
    }
  }, [usedThemes, themes, free])

  function handleStart() {
    const payload = { theme: free ? (freeText || 'Nenhum') : theme, time, selected: themes }
    onStartGame(payload)
  }

  return (
    <div style={{ padding: 20, maxWidth: 600, margin: '0 auto' }}>
      <h2 style={{ textAlign: 'center', marginBottom: 30 }}>Configuração</h2>

      <div style={{ marginTop: 12, padding: 16, borderRadius: 12 }}>
        <label style={{ fontWeight: 'bold', fontSize: 16 }}>Tema:</label>
        <div style={{ marginTop: 12, minHeight: 40, display: 'flex', alignItems: 'center' }}>
          {!free && <div style={{ fontSize: 18, fontWeight: 500 }}>{theme}</div>}
          {free && (
            <input 
              value={freeText} 
              onChange={(e) => setFreeText(e.target.value)} 
              placeholder="Digite o tema" 
              style={{ 
                padding: '10px 12px', 
                fontSize: 16, 
                border: '2px solid #5096e6', 
                borderRadius: 8, 
                width: '100%',
                outline: 'none'
              }}
            />
          )}
        </div>
        <div style={{ marginTop: 12, display: 'flex', gap: 10, flexWrap: 'wrap' }}>
          <button 
            onClick={() => { if (!free) setTheme(pickRandom(themes, usedThemes)) }}
            style={{
              background: '#5096e6',
              color: 'white',
              padding: '10px 20px',
              border: 'none',
              borderRadius: 8,
              fontSize: 15,
              cursor: 'pointer',
              flex: 1,
              minWidth: 120
            }}
          >
            Sortear
          </button>
          <button 
            onClick={() => { setFree(!free); setFreeText('') }}
            style={{
              background: free ? '#999' : '#5096e6',
              color: 'white',
              padding: '10px 20px',
              border: 'none',
              borderRadius: 8,
              fontSize: 15,
              cursor: 'pointer',
              flex: 1,
              minWidth: 120
            }}
          >
            {free ? 'Cancelar' : 'Tema Livre'}
          </button>
        </div>
      </div>

      <div style={{ marginTop: 20, padding: 16, borderRadius: 12 }}>
        <label style={{ fontWeight: 'bold', fontSize: 16 }}>Tempo:</label>
        <div style={{ marginTop: 12, textAlign: 'center' }}>
          <div style={{ fontSize: 32, fontWeight: 'bold', color: '#c83232' }}>{time}s</div>
        </div>
        <div style={{ marginTop: 12, display: 'flex', gap: 8, justifyContent: 'center' }}>
          <button 
            onClick={() => setTime(Math.max(10, time - 30))}
            style={{
              background: '#c83232',
              color: 'white',
              padding: '10px 12px',
              border: 'none',
              borderRadius: 8,
              fontSize: 14,
              cursor: 'pointer',
              flex: 1
            }}
          >-30s</button>
          <button 
            onClick={() => setTime(Math.max(10, time - 10))}
            style={{
              background: '#c83232',
              color: 'white',
              padding: '10px 12px',
              border: 'none',
              borderRadius: 8,
              fontSize: 14,
              cursor: 'pointer',
              flex: 1
            }}
          >-10s</button>
          <button 
            onClick={() => setTime(Math.min(999, time + 10))}
            style={{
              background: '#4caf50',
              color: 'white',
              padding: '10px 12px',
              border: 'none',
              borderRadius: 8,
              fontSize: 14,
              cursor: 'pointer',
              flex: 1
            }}
          >+10s</button>
          <button 
            onClick={() => setTime(Math.min(999, time + 30))}
            style={{
              background: '#4caf50',
              color: 'white',
              padding: '10px 12px',
              border: 'none',
              borderRadius: 8,
              fontSize: 14,
              cursor: 'pointer',
              flex: 1
            }}
          >+30s</button>
        </div>
      </div>

      <div style={{ marginTop: 30, display: 'flex', gap: 12 }}>
        <button 
          onClick={onBack}
          style={{
            background: '#999',
            color: 'white',
            padding: '12px 24px',
            border: 'none',
            borderRadius: 10,
            fontSize: 16,
            cursor: 'pointer',
            flex: 1
          }}
        >
          Voltar
        </button>
        <button 
          onClick={handleStart}
          style={{
            background: '#5096e6',
            color: 'white',
            padding: '12px 24px',
            border: 'none',
            borderRadius: 10,
            fontSize: 16,
            cursor: 'pointer',
            flex: 2,
            fontWeight: 'bold'
          }}
        >
          Iniciar
        </button>
      </div>
    </div>
  )
}

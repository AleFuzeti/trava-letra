import React, { useState, useEffect } from 'react'
import MenuScreen from './screens/MenuScreen'
import CategoryScreen from './screens/CategoryScreen'
import SetupScreen from './screens/SetupScreen'
import GameScreen from './screens/GameScreen'
import ResultScreen from './screens/ResultScreen'

export default function App() {
  const [route, setRoute] = useState('menu')
  const [payload, setPayload] = useState(null)
  const [darkMode, setDarkMode] = useState(false)
  const [usedThemes, setUsedThemes] = useState([])

  useEffect(() => {
    const appElement = document.querySelector('.app')
    if (appElement) {
      if (darkMode) {
        appElement.classList.add('dark-mode')
      } else {
        appElement.classList.remove('dark-mode')
      }
    }
    document.body.style.background = darkMode ? '#1a1a2e' : '#ffffff'
    document.body.style.color = darkMode ? '#e8e8e8' : '#000000'
  }, [darkMode])

  function go(next, data) {
    setPayload(data || null)
    setRoute(next)
  }

  function handleStartGame(data) {
    setUsedThemes([...usedThemes, data.theme])
    go('game', data)
  }

  function handlePlayAgain() {
    // Mantém os temas selecionados, mas remove os já usados
    const remainingThemes = (payload && payload.selected) || []
    go('setup', { selected: remainingThemes, usedThemes })
  }

  return (
    <div className="app" style={{ minHeight: '100vh' }}>
      {route === 'menu' && (
        <>
          <div style={{ position: 'fixed', top: 20, right: 20, zIndex: 1000, display: 'flex', gap: 10 }}>
            <button
              onClick={() => setDarkMode(false)}
              style={{
                border: darkMode ? 'none' : '2px solid #ffd700',
                cursor: 'pointer',
                padding: 8,
                borderRadius: '50%',
                boxShadow: '0 2px 8px rgba(0,0,0,0.2)',
                transition: 'all 0.2s'
              }}
            >
              <img src="/assets/sun.png" alt="Modo Claro" style={{ width: 32, height: 32, display: 'block' }} />
            </button>
            <button
              onClick={() => setDarkMode(true)}
              style={{
                border: darkMode ? '2px solid #4169e1' : 'none',
                cursor: 'pointer',
                padding: 8,
                borderRadius: '50%',
                boxShadow: '0 2px 8px rgba(0,0,0,0.2)',
                transition: 'all 0.2s'
              }}
            >
              <img src="/assets/moon.png" alt="Modo Escuro" style={{ width: 32, height: 32, display: 'block' }} />
            </button>
          </div>
          <MenuScreen onStart={() => go('categories')} darkMode={darkMode} />
        </>
      )}
      {route === 'categories' && (
        <CategoryScreen
          onBack={() => go('menu')}
          onNext={(selected) => { setUsedThemes([]); go('setup', { selected }) }}
        />
      )}
      {route === 'setup' && (
        <SetupScreen
          themes={(payload && payload.selected) || []}
          usedThemes={(payload && payload.usedThemes) || usedThemes}
          onBack={() => go('categories')}
          onStartGame={handleStartGame}
        />
      )}
      {route === 'game' && (
        <GameScreen
          theme={(payload && payload.theme) || 'Nenhum'}
          initialTime={(payload && payload.time) || 60}
          onGameOver={(result) => go('result', { result, selected: (payload && payload.selected) })}
        />
      )}
      {route === 'result' && (
        <ResultScreen
          result={(payload && payload.result) || 'lose'}
          onMenu={() => go('menu')}
          onPlayAgain={handlePlayAgain}
        />
      )}
    </div>
  )
}

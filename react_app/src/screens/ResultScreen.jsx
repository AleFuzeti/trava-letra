import React, { useState, useEffect } from 'react'

export default function ResultScreen({ result, onMenu, onPlayAgain }) {
  const [hoverMenu, setHoverMenu] = useState(false)
  const [hoverAgain, setHoverAgain] = useState(false)
  const [showEffect, setShowEffect] = useState(true)

  const win = result === 'win'

  useEffect(() => {
    // Remove o efeito após 3 segundos
    if (win) {
      const timer = setTimeout(() => {
        setShowEffect(false)
      }, 50000)
      return () => clearTimeout(timer)
    }
    const timer = setTimeout(() => {
      setShowEffect(false)
    }, 800)

    return () => clearTimeout(timer)
  }, [])

  return (
    <div style={{
      padding: 24,
      textAlign: 'center',
      minHeight: '100vh',
      display: 'flex',
      flexDirection: 'column',
      justifyContent: 'center',
      alignItems: 'center',
      position: 'relative',
      overflow: 'hidden'
    }}>
      {/* Efeito de fundo */}
      {showEffect && (
        <>
          {win ? (
            // Vitória: fogos em loop contínuo, opacidade 0.6
            <div style={{
              position: 'absolute',
              top: 0,
              left: 0,
              width: '100%',
              height: '100%',
              backgroundImage: `url(/assets/fireworks.gif)`,
              backgroundSize: 'cover',
              backgroundPosition: 'center',
              backgroundRepeat: 'no-repeat',
              opacity: 0.6,
              zIndex: 0,
              pointerEvents: 'none'
            }} />
          ) : (
            // Derrota: explosão uma vez, opacidade alta, por cima
            <img 
              src={`/assets/explosion.gif?t=${Date.now()}`}
              alt="Explosão"
              style={{
                position: 'absolute',
                top: '50%',
                left: '50%',
                transform: 'translate(-50%, -50%)',
                width: '100%',
                height: '100%',
                objectFit: 'cover',
                opacity: 1.0,
                zIndex: 10,
                pointerEvents: 'none'
              }}
            />
          )}
        </>
      )}

      <div style={{
        borderRadius: 20,
        marginBottom: 40,
        position: 'relative',
        zIndex: win ? 20 : 1
      }}>
        <h1 style={{
          fontSize: 48,
          margin: 0,
          fontWeight: 'bold',
          color: win ? '#1a8537' : '#cf2323',
          textShadow: '2px 2px 4px rgba(0,0,0,0.1)'
        }}>
          {win ? 'VOCÊS' : 'VOCÊ'}
        </h1>
        <h1 style={{
          fontSize: 48,
          margin: 0,
          fontWeight: 'bold',
          color: win ? '#1a8537' : '#cf2323',
          textShadow: '2px 2px 4px rgba(0,0,0,0.1)'
        }}>
          {win ? 'GANHARAM!' : 'PERDEU!'}
        </h1>
      </div>

      <div style={{ marginTop: 20, display: 'flex', gap: 16, justifyContent: 'center', flexWrap: 'wrap', position: 'relative', zIndex: win ? 20 : 1 }}>
        <button
          onMouseEnter={() => setHoverMenu(true)}
          onMouseLeave={() => setHoverMenu(false)}
          onClick={onMenu}
          style={{
            background: hoverMenu ? '#757575' : '#999',
            color: 'white',
            padding: '14px 28px',
            border: 'none',
            borderRadius: 12,
            fontSize: 16,
            fontWeight: 'bold',
            cursor: 'pointer',
            transition: 'all 0.2s',
            boxShadow: hoverMenu ? '0 6px 12px rgba(0,0,0,0.3)' : '0 4px 8px rgba(0,0,0,0.2)',
            transform: hoverMenu ? 'translateY(-2px)' : 'translateY(0)'
          }}
        >
          MENU
        </button>
        <button
          onMouseEnter={() => setHoverAgain(true)}
          onMouseLeave={() => setHoverAgain(false)}
          onClick={onPlayAgain}
          style={{
            background: hoverAgain ? '#64aafd' : '#5096e6',
            color: 'white',
            padding: '14px 28px',
            border: 'none',
            borderRadius: 12,
            fontSize: 16,
            fontWeight: 'bold',
            cursor: 'pointer',
            transition: 'all 0.2s',
            boxShadow: hoverAgain ? '0 6px 12px rgba(0,0,0,0.3)' : '0 4px 8px rgba(0,0,0,0.2)',
            transform: hoverAgain ? 'translateY(-2px)' : 'translateY(0)'
          }}
        >
          JOGAR NOVAMENTE
        </button>
      </div>
    </div>
  )
}

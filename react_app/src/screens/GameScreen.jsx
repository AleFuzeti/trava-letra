import React, { useEffect, useState, useRef } from 'react'
import SoundManager from '../sound/SoundManager'

const ALL_LETTERS = 'ABCDEFGHIJKLMNOPQRSTUVWXZ'.split('') // no Y
const soundManager = new SoundManager()

export default function GameScreen({ theme, initialTime = 60, onGameOver }) {
  const [timeLeft, setTimeLeft] = useState(initialTime)
  const [activeLetters, setActiveLetters] = useState(ALL_LETTERS.slice())
  const [hovered, setHovered] = useState(null)
  const timerRef = useRef(null)
  const currentLoopRef = useRef(null) // track current bg loop: 'skow', 'fast', 'mega'
  const megaStartedRef = useRef(false) // once mega starts, don't switch back

  useEffect(() => {
    // Load manifest and start initial loop
    soundManager.loadManifest('/assets/manifest.json').then(() => {
      // Start with skow if time > 30, otherwise fast
      if (initialTime > 30) {
        soundManager.playLoop('skow')
        currentLoopRef.current = 'skow'
      } else {
        soundManager.playLoop('fast')
        currentLoopRef.current = 'fast'
      }
    })

    timerRef.current = setInterval(() => {
      setTimeLeft((t) => {
        if (t <= 1) {
          clearInterval(timerRef.current)
          soundManager.stopLoop()
          // alarm with 5s max
          soundManager.playOnceWithOptions('alarm', 5000, false)
          onGameOver('lose')
          return 0
        }
        return t - 1
      })
    }, 1000)

    return () => {
      clearInterval(timerRef.current)
      soundManager.stopLoop()
    }
  }, [onGameOver, initialTime])

  useEffect(() => {
    if (activeLetters.length === 0) {
      clearInterval(timerRef.current)
      soundManager.stopLoop()
      // victory with 5s max
      soundManager.playOnceWithOptions('victory', 5000, false)
      onGameOver('win')
    }
  }, [activeLetters, onGameOver])

  // Background loop transitions based on time
  useEffect(() => {
    // Switch skow -> fast at 30s
    if (timeLeft === 30 && currentLoopRef.current === 'skow') {
      soundManager.playLoop('fast')
      currentLoopRef.current = 'fast'
    }
    
    // Switch to mega at 10s and stay there
    if (timeLeft === 10 && !megaStartedRef.current) {
      soundManager.playLoop('mega')
      currentLoopRef.current = 'mega'
      megaStartedRef.current = true
    }
  }, [timeLeft])

  function handlePick(letter) {
    setActiveLetters((prev) => {
      if (!prev.includes(letter)) return prev
      const next = prev.filter((l) => l !== letter)
      // If time < 10, add 3s
      setTimeLeft((t) => (t < 10 ? t + 3 : t))
      return next
    })
  }

  return (
    <div style={{ padding: 16 }}>
      <h3 style={{ textAlign: 'center' }}>{theme}</h3>
      <div style={{ textAlign: 'center', marginTop: 8 }}>
        <strong style={{ color: timeLeft < 10 ? '#ff3333' : '#c83232' }}>{timeLeft}s</strong>
      </div>

      <div style={{ marginTop: 20, display: 'grid', gridTemplateColumns: 'repeat(5, 1fr)', gap: 10 }}>
        {ALL_LETTERS.map((letter) => {
          const active = activeLetters.includes(letter)
          return (
            <button
              key={letter}
              onMouseEnter={() => setHovered(letter)}
              onMouseLeave={() => setHovered(null)}
              onClick={() => active && handlePick(letter)}
              disabled={!active}
              style={{
                padding: 18,
                borderRadius: 8,
                background: active ? (hovered === letter ? '#64aafd' : '#5096e6') : '#ddd',
                color: active ? 'white' : '#999',
                border: 'none',
                fontSize: 20,
                cursor: active ? 'pointer' : 'default'
              }}
            >
              {letter}
            </button>
          )
        })}
      </div>
    </div>
  )
}

import React, { useState } from 'react'

export default function MenuScreen({ onStart, darkMode }) {
  const [hover, setHover] = useState(false)

  return (
    <div style={{ padding: 24, textAlign: 'center' }}>
      <h1 style={{ fontSize: 80, marginTop: 40, marginBottom: 10, color: darkMode ? '#5096e6' : '#323296', fontWeight: 'bold' }}>TRAVA</h1>
      <h1 style={{ fontSize: 80, marginTop: 0, color: darkMode ? '#5096e6' : '#323296', fontWeight: 'bold' }}>LETRA</h1>

      <div style={{ marginTop: 40 }}>
        <button
          onMouseEnter={() => setHover(true)}
          onMouseLeave={() => setHover(false)}
          onClick={onStart}
          style={{
            background: hover ? '#64aafd' : '#5096e6',
            color: 'white',
            padding: '14px 28px',
            border: 'none',
            borderRadius: 12,
            fontSize: 18,
            cursor: 'pointer'
          }}
        >
          INICIAR
        </button>
      </div>

      <div style={{ position: 'fixed', bottom: 40, left: 0, right: 0, textAlign: 'center', color: darkMode ? '#999' : '#666', padding: '0 20px' }}>
        <div>made by @fuzeti_ale</div>
        <div style={{ fontSize: 13, marginTop: 4, opacity: 0.8 }}>v2.0</div>
      </div>
    </div>
  )
}

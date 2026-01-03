import React, { useState, useRef, useEffect } from 'react'

// Full category set ported from original Python `category_screen.py`
const CATEGORIES = {
  "Tradicionais": [
    "Cor",
    "Animal",
    "Comida",
    "Objeto",
    "Profissão",
    "Parte do corpo",
    "Nome",
    "CEP",
    "Marca",
    "Minha sogra é"
  ],
  "Pessoas e Personagens": [
    "Personagem",
    "Heróis",
    "Vilões",
    "Famoso",
    "Atletas",
    "Figuras históricas",
    "YouTuber",
    "Time",
    "Pokémon"
  ],
  "Cultura e Entretenimento": [
    "Filme ou Série",
    "Programa de TV",
    "Música",
    "Desenho",
    "Livros",
    "Video games",
    "App",
    "Instrumento musical"
  ],
  "Lugares e Ambientes": [
    "Lojas",
    "O que tem na praia",
    "O que tem na floresta",
    "O que tem no oceano",
    "O que tem na fazenda",
    "O que tem no circo",
    "O que tem no museu",
    "O que tem na festa",
    "O que tem no banheiro",
    "O que tem no casamento",
    "Nesse quarto tem"
  ],
  "Objetos": [
    "Eletrônicos",
    "Utensílios de cozinha",
    "Utensílios de escritório",
    "Brinquedos",
    "Móveis",
    "Coisas moles",
    "Coisas duras",
    "Coisas molhadas",
    "Coisas grudentas",
    "Coisas quentes",
    "Coisas frias",
    "Coisas altas",
    "Coisas retas",
    "Coisas fedorentas",
    "Coisas cheirosas",
    "Coisas assustadoras"
  ],
  "Natureza, Corpo e Saúde": [
    "Plantas e árvores",
    "Raça de cães e gatos",
    "Emoções",
    "Hábitos ruins",
    "Motivos para fazer terapia",
    "Nome de remédio"
  ],
  "Cores": [
    "Algo Azul",
    "Algo Amarelo",
    "Algo Verde",
    "Algo Vermelho",
    "Algo Roxo",
    "Algo Laranja",
    "Algo Rosa",
    "Algo Preto",
    "Algo Branco"
  ],
  "Palavras": [
    "Palavra com 3 letras",
    "Palavra com 4 letras",
    "Palavra com 5 letras",
    "Xingamentos"
  ],
  "Criativos": [
    "Pior presente para dar",
    "Não faça no 1º encontro",
    "Red flag em relacionamento",
    "Monstros e mitologias",
    "Deveria ser crime",
    "Coisa de rico"
  ]
}

export default function CategoryScreen({ onBack, onNext, darkMode }) {
  const [selected, setSelected] = useState(new Set())
  const [expanded, setExpanded] = useState(() => {
    const m = {}
    Object.keys(CATEGORIES).forEach((k) => (m[k] = false))
    return m
  })
  const parentRefs = useRef({})

  useEffect(() => {
    // update indeterminate state of parent checkboxes
    Object.entries(parentRefs.current).forEach(([cat, ref]) => {
      if (!ref) return
      const items = CATEGORIES[cat] || []
      const checkedCount = items.filter((it) => selected.has(it)).length
      ref.indeterminate = checkedCount > 0 && checkedCount < items.length
      ref.checked = checkedCount === items.length && items.length > 0
    })
  }, [selected])

  function toggleItem(item) {
    const s = new Set(selected)
    if (s.has(item)) s.delete(item)
    else s.add(item)
    setSelected(s)
  }

  function toggleParent(category) {
    const items = CATEGORIES[category] || []
    const allSelected = items.every((it) => selected.has(it))
    const s = new Set(selected)
    if (allSelected) {
      items.forEach((it) => s.delete(it))
    } else {
      items.forEach((it) => s.add(it))
    }
    setSelected(s)
  }

  function toggleSelectAll() {
    const allItems = Object.values(CATEGORIES).flat()
    const allSelected = allItems.length > 0 && allItems.every((it) => selected.has(it))
    const s = new Set()
    if (!allSelected) allItems.forEach((it) => s.add(it))
    setSelected(s)
  }

  function handleNext() {
    if (selected.size === 0) return
    onNext(Array.from(selected))
  }

  return (
    <div className="container">
      <h2 style={{ textAlign: 'center', marginBottom: 20 }}>Escolha as categorias</h2>
      <div style={{ padding: 12 }} className="select-all-bar">
        <label style={{ display: 'flex', gap: 8, alignItems: 'center' }}>
          <input type="checkbox" onChange={toggleSelectAll} checked={(() => {
            const all = Object.values(CATEGORIES).flat()
            return all.length > 0 && all.every((it) => selected.has(it))
          })()} />
          <strong>Selecionar tudo</strong>
        </label>
        
      </div>

      <div className="category-list">
        {Object.entries(CATEGORIES).map(([cat, items]) => (
          <div key={cat} className="category">
            <div className="category-header">
              <label style={{ display:'flex', alignItems:'center', gap:8 }}>
                <input
                  ref={(el) => (parentRefs.current[cat] = el)}
                  type="checkbox"
                  onChange={() => toggleParent(cat)}
                />
              </label>
              <div className="category-title" onClick={() => setExpanded((s) => ({ ...s, [cat]: !s[cat] }))} style={{ cursor: 'pointer' }}>{cat}</div>
              <button className="expand-toggle" onClick={() => setExpanded((s) => ({ ...s, [cat]: !s[cat] }))}>
                {expanded[cat] ? '▾' : '▸'}
              </button>
            </div>

            {expanded[cat] && (
              <div className="items">
                {items.map((it) => (
                  <label key={it} className="item">
                    <input type="checkbox" checked={selected.has(it)} onChange={() => toggleItem(it)} />
                    <span>{it}</span>
                  </label>
                ))}
              </div>
            )}
          </div>
        ))}
      </div>

      <div style={{ padding: 12, display: 'flex', gap: 8 }}>
        <button className="btn" onClick={onBack} style={{ background: '#999' }}>Voltar</button>
        <button className="btn" onClick={handleNext} style={{ marginLeft: 'auto', background: '#5096e6' }}>Jogar</button>
      </div>
    </div>
  )
}

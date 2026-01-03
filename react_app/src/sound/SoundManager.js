// Simple SoundManager for web using HTMLAudioElement.
// Usage: create instance, call setAssetsMap({ skow: ['/assets/skow/1.mp3'], alarm: [...] })
// Then call playLoop('skow'), playOnce('alarm'), stopLoop(), setVolume('skow', 0.5)

export default class SoundManager {
  constructor() {
    this.sounds = {
      skow: [],
      fast: [],
      alarm: [],
      victory: [],
      mega: []
    }
    this._bgAudio = null
    this._alarmAudio = null
    this.volumes = { skow: 0.6, fast: 0.8, alarm: 1.0, victory: 1.0, mega: 1.0 }
  }

  setAssetsMap(map = {}) {
    // map: { category: [url, ...] }
    Object.keys(this.sounds).forEach((cat) => {
      const list = map[cat] || []
      this.sounds[cat] = list.map((url) => this._createAudio(url, this.volumes[cat]))
    })
  }

  async loadManifest(manifestUrl = '/assets/manifest.json') {
    try {
      const resp = await fetch(manifestUrl)
      if (!resp.ok) return
      const map = await resp.json()
      this.setAssetsMap(map)
    } catch (e) {
      // ignore
    }
  }

  _createAudio(url, vol = 1.0) {
    try {
      const a = new Audio(url)
      a.preload = 'auto'
      a.volume = typeof vol === 'number' ? vol : 1.0
      return a
    } catch (e) {
      return null
    }
  }

  _chooseRandom(cat) {
    const list = (this.sounds[cat] || []).filter(Boolean)
    if (!list.length) return null
    return list[Math.floor(Math.random() * list.length)]
  }

  hasSound(cat) {
    const list = this.sounds[cat] || []
    return list.filter(Boolean).length > 0
  }

  playLoop(cat) {
    const aud = this._chooseRandom(cat)
    if (!aud) return
    try {
      if (this._bgAudio && this._bgAudio !== aud) {
        this._bgAudio.pause()
        this._bgAudio.currentTime = 0
      }
      this._bgAudio = aud
      aud.loop = true
      aud.volume = this.volumes[cat] ?? aud.volume
      aud.play().catch(() => {})
    } catch (e) {}
  }

  stopLoop() {
    if (this._bgAudio) {
      try { this._bgAudio.pause(); this._bgAudio.currentTime = 0 } catch(e) {}
      this._bgAudio = null
    }
  }

  playOnce(cat) {
    const aud = this._chooseRandom(cat)
    if (!aud) return
    try {
      const clone = aud.cloneNode()
      clone.loop = false
      clone.volume = this.volumes[cat] ?? clone.volume
      clone.play().catch(() => {})
      // automatically remove reference after end
      clone.addEventListener('ended', () => { try { clone.src = '' } catch(e) {} })
    } catch (e) {}
  }

  playOnceWithOptions(cat, maxtimeMs = 0, stopBg = false) {
    const aud = this._chooseRandom(cat)
    if (!aud) return
    try {
      if (stopBg && this._bgAudio) {
        try { this._bgAudio.pause(); this._bgAudio.currentTime = 0 } catch(e) {}
        this._bgAudio = null
      }

      const player = new Audio(aud.src)
      player.preload = 'auto'
      player.loop = false
      player.volume = this.volumes[cat] ?? player.volume
      player.play().catch(() => {})

      let timeoutId = null
      if (maxtimeMs && maxtimeMs > 0) {
        timeoutId = setTimeout(() => {
          try { player.pause(); player.currentTime = 0 } catch(e) {}
        }, maxtimeMs)
      }

      player.addEventListener('ended', () => {
        try { player.src = '' } catch(e) {}
        if (timeoutId) clearTimeout(timeoutId)
      })

      return player
    } catch (e) {}
  }

  setVolumes(map = {}) {
    Object.entries(map).forEach(([k, v]) => {
      let vf = Number(v)
      if (Number.isNaN(vf)) return
      if (vf > 1.5) vf = Math.max(0, Math.min(10, vf)) / 10
      vf = Math.max(0, Math.min(1, vf))
      this.volumes[k] = vf
      ;(this.sounds[k] || []).forEach((a) => { try { if (a) a.volume = vf } catch(e) {} })
    })
  }
}

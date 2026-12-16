const $ = s => document.querySelector(s)
const all = s => document.querySelectorAll(s)
const menu = $('.menu')
function toggle(on){
  const nav = $('nav')
  if (!nav || !menu) return
  nav.classList.toggle('show', on)
  menu.setAttribute('aria-expanded', on)
}
document.addEventListener('click', e => {
  const langs = $('.langs')
  if (langs && !e.target.closest('.langs')) langs.open = false
  if (menu) toggle(Boolean(e.target.closest('.menu')) && !$('nav')?.classList.contains('show'))
  const copyBtn = e.target.closest('[data-copy]')
  if (copyBtn) {
    navigator.clipboard?.writeText(copyBtn.dataset.copy).then(() => {
      const prev = copyBtn.textContent
      copyBtn.textContent = copyBtn.dataset.copied || prev
      setTimeout(() => { copyBtn.textContent = prev }, 1800)
    }).catch(() => {})
    return
  }
  const trigger = e.target.closest('[data-open]')
  if (trigger) {
    const d = $('#' + trigger.dataset.open)
    if (!d) return
    if (d.id === 'video') {
      const vid = d.querySelector('video')
      const title = d.querySelector('h2')
      if (vid && trigger.dataset.videoSrc) vid.src = trigger.dataset.videoSrc
      if (title && trigger.dataset.videoTitle) title.textContent = trigger.dataset.videoTitle
      d.showModal()
      if (vid) vid.play().catch(() => {})
    } else {
      d.showModal()
    }
  }
  if (e.target.closest('.close')) e.target.closest('dialog')?.close()
  if (e.target.matches('dialog') && !e.target.contains(document.elementFromPoint(e.clientX, e.clientY)?.parentElement)) {
    const b = e.target.getBoundingClientRect()
    if (e.clientX < b.left || e.clientX > b.right || e.clientY < b.top || e.clientY > b.bottom) e.target.close()
  }
})
const videoDialog = $('#video')
if (videoDialog) {
  videoDialog.onclose = () => {
    const vid = videoDialog.querySelector('video')
    if (vid) vid.pause()
  }
}
const drawingEl = $('.drawing')
if (drawingEl) {
  const state = { part: 0, side: 0 }
  const assets = new URL('.', drawingEl.src)
  all('[data-switch]').forEach(group => {
    const key = group.dataset.switch
    Array.from(group.children).forEach((btn, i) => btn.onclick = () => {
      state[key] = i
      all('[data-switch]').forEach(g => Array.from(g.children).forEach((b, j) =>
        b.setAttribute('aria-pressed', j === state[g.dataset.switch])))
      all('.drawing').forEach(img => {
        img.src = new URL((state.part ? 'plan-table_' : 'plan-') + (state.side ? 'after' : 'before') + '.webp', assets)
        const sideCtrl = $('[data-switch="side"]')
        if (sideCtrl) img.alt = sideCtrl.children[state.side].textContent
      })
    })
  })
}

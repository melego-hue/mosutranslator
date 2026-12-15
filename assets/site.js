const $ = s => document.querySelector(s)
const all = s => document.querySelectorAll(s)
const menu = $('.menu')
function toggle(on){
  $('nav').classList.toggle('show', on)
  menu.setAttribute('aria-expanded', on)
}
document.addEventListener('click', e => {
  if (!e.target.closest('.langs')) $('.langs').open = false
  toggle(Boolean(e.target.closest('.menu')) && !$('nav').classList.contains('show'))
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
    d.showModal()
    if (d.id === 'video') $('video').play().catch(()=>{})
  }
  if(e.target.closest('.close')) e.target.closest('dialog').close()
  if(e.target.matches('dialog') && !e.target.contains(document.elementFromPoint(e.clientX,e.clientY)?.parentElement)){
    const b=e.target.getBoundingClientRect()
    if(e.clientX<b.left || e.clientX>b.right || e.clientY<b.top || e.clientY>b.bottom)e.target.close()
  }
})
$('#video').onclose = () => $('video').pause()
const state = {part:0,side:0}
const assets = new URL('.', $('.drawing').src)
all('[data-switch]').forEach(group => {
  const key = group.dataset.switch
  Array.from(group.children).forEach((btn,i) => btn.onclick = () => {
    state[key] = i
    all('[data-switch]').forEach(g => Array.from(g.children).forEach((b,j) =>
      b.setAttribute('aria-pressed', j === state[g.dataset.switch])))
    all('.drawing').forEach(img => {
      img.src = new URL((state.part?'plan-table_':'plan-') + (state.side?'after':'before') + '.webp',assets)
      img.alt = $('[data-switch="side"]').children[state.side].textContent
    })
  })
})

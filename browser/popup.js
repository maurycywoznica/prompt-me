const start = document.querySelector('#start')
const save = document.querySelector('#save')
const content = document.querySelector('#content')
const action = document.querySelector('#action')
const label = document.querySelector('label')
const help = document.querySelector('#help')
const output = document.querySelector('output')
const initial = { label: label.textContent, help: help.textContent, hint: content.placeholder }
const drafts = { start: '', save: '' }
let mode = 'start'
let instructions = ''

action.disabled = true
fetch('prompt-me.txt').then(response => {
  if (!response.ok) throw new Error()
  return response.text()
}).then(text => {
  instructions = text.trim()
  action.disabled = false
}).catch(() => {
  output.textContent = 'Brakuje instrukcji prompt-me.txt. Sprawdź pliki rozszerzenia.'
})

function selectMode(next) {
  drafts[mode] = content.value
  mode = next
  const writing = mode === 'start'
  content.value = drafts[mode]
  start.setAttribute('aria-pressed', String(writing))
  save.setAttribute('aria-pressed', String(!writing))
  label.textContent = writing ? initial.label : 'Gotowy prompt'
  help.textContent = writing ? initial.help : 'Wklej tekst z bloku odpowiedzi. Plik będzie zawierał dokładnie treść pola.'
  content.placeholder = writing ? initial.hint : 'Wklej tutaj gotowy prompt z czatu'
  action.textContent = writing ? 'Kopiuj do czatu' : 'Pobierz prompt.txt'
  output.textContent = ''
  content.focus()
}

start.onclick = () => selectMode('start')
save.onclick = () => selectMode('save')
content.oninput = () => { output.textContent = '' }

action.onclick = async () => {
  if (mode === 'start') {
    const task = content.value.trim()
    const text = task.startsWith(instructions) ? task : [instructions, task && 'Moje zadanie\n' + task].filter(Boolean).join('\n\n')
    try {
      await navigator.clipboard.writeText(text)
      output.textContent = 'Skopiowano. Wklej tekst do czatu AI.'
    } catch {
      content.value = text
      content.select()
      output.textContent = 'Skopiuj zaznaczoną instrukcję ręcznie.'
    }
    return
  }
  if (!content.value.trim()) {
    output.textContent = 'Najpierw wklej gotowy prompt.'
    return
  }
  const link = document.createElement('a')
  link.download = 'prompt.txt'
  link.href = URL.createObjectURL(new Blob([content.value], {type: 'text/plain;charset=utf-8'}))
  link.click()
  setTimeout(() => URL.revokeObjectURL(link.href), 1000)
}

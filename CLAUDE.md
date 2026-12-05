# Noemi · medios (notes for Claude)
- Public repo with GitHub Pages: https://laform-git.github.io/noemi/ . Player = index.html, list = medios.json.
- Only Oscar's own recordings or free content. Never copyrighted files (Bishop Barron / Word on Fire, Audible, purchased music): those go as links ("enlace") or in the private iCloud folder.
- Add media: file in audio/ or video/ (under 100 MB each; keep the repo under ~1 GB), then one line in medios.json: {"titulo": "...", "archivo": "audio/nombre.mp3"} or {"titulo": "...", "enlace": "https://..."}.
- Titles in Spanish, short, clear: VoiceOver reads them as buttons.
- Replacing a file keeps the old copy in git history; avoid re-uploading big files.
- No family names, addresses or private notes beyond the first name.
- Lecturas (Texto): source = _fuente/lecturas/<name>.md (format in _fuente/lecturas/LEEME.md). Edit the .md, run python3 _fuente/lecturas/build.py, then list it in medios.json → "texto". Never hand-edit lecturas/*.html.
- STANDING RULES for everything in her library (Oscar 261203): always written for age 9–10, Spanish (MX); paged (one part per screen, big Siguiente/Anterior, Índice) for VoiceOver; every reading includes an age-appropriate meditation (sound/touch/smell imagery, never visual); she reads only with VoiceOver and touch, never with eyes.
- Reading pages: lecturas/lectura.js gives each page ONE hidden <p class="bloque sr"> with all its text, covering the page; the visible text is aria-hidden. VoiceOver reads the whole page in one swipe or touch (role="text" alone still split it). Focus goes to that paragraph on Siguiente/Anterior.

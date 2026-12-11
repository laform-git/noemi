/* Lecturas de «Mi librería»: una parte por pantalla, para VoiceOver.
   Al cambiar de página el foco va al texto de la página, y VoiceOver lo lee completo. */
(function(){
  var pags=[].slice.call(document.querySelectorAll('.pag')); if(pags.length<2) return;
  var sig=document.getElementById('sig'), ant=document.getElementById('ant'), ind=document.getElementById('indice'), pager=document.getElementById('pager');
  pager.hidden=false; ind.hidden=false; document.body.classList.add('paginado');
  // Cada página es UN SOLO párrafo para VoiceOver, para que lo lea completo de una vez.
  // (role="text" no basta: con títulos y párrafos adentro, VoiceOver lo vuelve a partir en pedacitos.)
  // Lo que se ve queda escondido para VoiceOver (aria-hidden) y un párrafo invisible lleva todo el texto.
  function frase(t){ t=t.replace(/\s+/g,' ').trim(); return t && !/[.!?¡¿:;»"…]$/.test(t) ? t+'.' : t; }
  pags.forEach(function(p,i){
    var vis=document.createElement('div'); vis.className='visual'; vis.setAttribute('aria-hidden','true');
    if(i>0){ var cnt=document.createElement('p'); cnt.className='cnt'; cnt.textContent='Página '+i+' de '+(pags.length-1)+'.'; vis.appendChild(cnt); }
    while(p.firstChild) vis.appendChild(p.firstChild);
    var partes=[].map.call(vis.children,function(e){return frase(e.textContent)}).filter(Boolean);
    var blk=document.createElement('p'); blk.className='bloque sr'; blk.tabIndex=-1; blk.textContent=partes.join(' ');
    p.appendChild(blk); p.appendChild(vis); });
  var key='lectura:'+location.pathname, menu=null;
  // índice
  menu=document.createElement('section'); menu.className='pag indice';
  menu.innerHTML='<h2 tabindex="-1">Índice</h2><p>Toca dos veces la parte que quieras leer.</p><ol class="lista"></ol>';
  var ol=menu.querySelector('ol');
  pags.forEach(function(p,i){ if(i===0) return; var li=document.createElement('li'); var b=document.createElement('button'); b.type='button'; b.className='b parte'; b.textContent=p.getAttribute('data-t'); b.onclick=function(){go(i)}; li.appendChild(b); ol.appendChild(li); });
  document.getElementById('texto').appendChild(menu);
  function go(i){
    if(i<0||i>=pags.length) return;
    pags.forEach(function(p,k){p.hidden=k!==i}); menu.hidden=true; pager.hidden=false;
    ant.hidden=i===0; sig.textContent = i===0 ? 'Empezar' : (i===pags.length-1 ? 'Volver a Mi librería' : 'Siguiente');
    sig.onclick = i===pags.length-1 ? function(){location.href='../libreria.html'} : function(){go(i+1)};
    ant.onclick=function(){go(i-1)};
    var h=pags[i].querySelector('.bloque');
    try{localStorage.setItem(key,i)}catch(e){}
    if(location.hash!=='#p'+i) history.replaceState(null,'','#p'+i);
    window.scrollTo(0,0); if(h){h.tabIndex=-1; setTimeout(function(){h.focus({preventScroll:true})},80);}
  }
  ind.onclick=function(){ pags.forEach(function(p){p.hidden=true}); menu.hidden=false; pager.hidden=true; window.scrollTo(0,0); setTimeout(function(){menu.querySelector('h2').focus()},80); };
  var start=parseInt((location.hash.match(/^#p(\d+)$/)||[])[1],10);
  if(isNaN(start)){ try{start=parseInt(localStorage.getItem(key),10)}catch(e){} }
  go(isNaN(start)?0:start);
})();

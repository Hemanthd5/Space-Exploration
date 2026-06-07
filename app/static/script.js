function performSearch(){
  const q=document.getElementById('search')?.value;
  if(!q) return;
  fetch(`/search?query=${encodeURIComponent(q)}`).then(r=>r.json()).then(d=>{
    // simple client-side display
    const results=document.getElementById('results');
    if(!results) return;
    results.innerHTML='';
    d.results.forEach(name=>{
      const b=document.createElement('div');
      b.innerText=name; results.appendChild(b);
    });
  });
}

// Smooth scroll for hero buttons (if any)
document.addEventListener('DOMContentLoaded', ()=>{
  document.querySelectorAll('a[href^="#"]').forEach(a=>{
    a.addEventListener('click', e=>{
      e.preventDefault();
      document.querySelector(a.getAttribute('href'))?.scrollIntoView({behavior:'smooth'});
    });
  });
});

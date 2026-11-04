(async () => {
  const root=document.getElementById('gallery-root'), nav=document.getElementById('country-nav');
  const viewer=document.getElementById('viewer'), pic=viewer.querySelector('img'), cap=viewer.querySelector('.viewer-caption');
  const escapeText=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  try {
    const response=await fetch('assets/gallery-manifest.json',{cache:'no-store'});
    if(!response.ok)throw new Error('Album index is unavailable');
    const data=await response.json(); let total=0;
    nav.innerHTML=data.countries.map(c=>'<a href="#country-'+escapeText(c.slug)+'">'+escapeText(c.name)+'</a>').join('')+'<a href="#cycling">Cycling</a>';
    root.innerHTML=data.countries.map((country,i)=>{
      const cities=country.cities.map(city=>{
        total+=city.photos.length;
        let content=city.photos.length?'<div class="photo-grid">'+city.photos.map(p=>'<button class="gallery-image" type="button" data-file="'+escapeText(p.file)+'" data-title="'+escapeText(p.title)+'" aria-label="View '+escapeText(p.title)+'"><img loading="lazy" decoding="async" src="'+escapeText(p.file)+'" alt="'+escapeText(p.title)+', '+escapeText(city.name)+'"><span class="gallery-photo-caption">'+escapeText(p.title)+'</span></button>').join('')+'</div>':'<div class="empty-album"><span>Selected photos coming soon</span></div>';
        return '<article class="city-card" id="city-'+escapeText(country.slug)+'-'+escapeText(city.slug)+'">'+content+'<div class="city-card-title"><h3>'+escapeText(city.name)+'</h3><span>'+city.photos.length+' PHOTOS</span></div></article>';
      }).join('');
      return '<section class="country-block" id="country-'+escapeText(country.slug)+'"><div class="country-head"><h2>'+escapeText(country.name)+'</h2><p>'+country.cities.length+' CITIES</p></div><div class="cities-grid">'+cities+'</div></section>';
    }).join('');
    
    const cyclingRoot=document.getElementById('cycling-root');
    const ridingPhotos=Array.isArray(data.cycling?.photos)?data.cycling.photos:[];
    if(cyclingRoot){
      cyclingRoot.innerHTML=ridingPhotos.length
        ?'<div class="cycling-grid">'+ridingPhotos.map(p=>'<button class="gallery-image cycling-image" type="button" data-file="'+escapeText(p.file)+'" data-title="'+escapeText(p.title)+'" aria-label="View '+escapeText(p.title)+'"><img loading="lazy" decoding="async" src="'+escapeText(p.file)+'" alt="'+escapeText(p.title)+', cycling"><span class="gallery-photo-caption">'+escapeText(p.title)+'</span></button>').join('')+'</div>'
        :'<div class="cycling-empty">Cycling photographs coming soon.</div>';
    }
    document.querySelector('.gallery-main').addEventListener('click',e=>{const b=e.target.closest('.gallery-image');if(!b)return;pic.src=b.dataset.file;pic.alt=b.dataset.title;cap.textContent=b.dataset.title;viewer.showModal();});
    viewer.querySelector('.viewer-close').addEventListener('click',()=>viewer.close());
    viewer.addEventListener('click',e=>{if(e.target===viewer)viewer.close();});
  }catch(err){root.innerHTML='<p class="loading-message">The gallery index could not be loaded. Please use a local web server for previews.</p>';}
})();
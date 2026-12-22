const menu = document.querySelector('#menu'), links = document.querySelector('#links');
function toggle(open) {
  links.classList.toggle('open',open);
  menu.setAttribute('aria-expanded',String(open));
}
menu.onclick=()=>toggle(!links.classList.contains('open'));
document.addEventListener('keydown',e=>{
  if(e.key==='Escape' && links.classList.contains('open')) {toggle(false); menu.focus();}
});
const form=document.querySelector('form[data-phone]');
if(form){
  const params=new URLSearchParams(location.search), fields=form.elements;
  const choice=params.get('service');
  if (/^[0-3]$/.test(choice)) fields.service.selectedIndex=Number(choice);
  if(params.has('area')) fields.area.focus();
  fields.day.min=new Date().toLocaleDateString('sv-SE',{timeZone:'Africa/Johannesburg'});
  const result=document.querySelector('#result'), copy=document.querySelector('#copy'), next=document.querySelector('#continue');
  const required=[fields.area,fields.namedItem('size')];
  form.oninput=()=>{result.hidden=true; required.forEach(f=>f.setCustomValidity('')); copy.textContent='Copy request'};
  form.onsubmit=e=>{
    e.preventDefault();
    // "required" accepts spaces, so check the trimmed value too.
    const blank=required.find(f=>!f.value.trim());
    if(blank){blank.setCustomValidity('Please fill in this field.');blank.reportValidity();return;}
    const request=['Hello Pure Quality, please confirm availability and pricing.',...[
      ['Service',fields.service.value],['Area',fields.area.value],['Property size',fields.namedItem('size').value],
      ['Preferred date',fields.day.value],['Priorities',fields.notes.value]
    ].filter(([,value])=>value.trim()).map(([label,value])=>label+': '+value.trim())].join('\n');
    // Hand the draft to the enquiry form in this tab only. Never put it in the URL.
    if(next)next.onclick=()=>{try{sessionStorage.setItem('pq-quote',request)}catch{}};
    result.querySelector('pre').textContent=request;
    const send=document.querySelector('#send');
    if(form.dataset.phone){
      send.href='https://wa.me/'+form.dataset.phone+'?text='+encodeURIComponent(request);
      send.hidden=false;
    }
    result.hidden=false;
    result.scrollIntoView({block:'center'});
    result.focus({preventScroll:true});
    copy.onclick=async()=>{
      try{await navigator.clipboard.writeText(request);copy.textContent='Copied'}
      catch{window.getSelection().selectAllChildren(result.querySelector('pre'));copy.textContent='Selected. Now copy it'}
    };
  };
}
const matchForm=document.querySelector('#match');
if(matchForm)matchForm.onsubmit=event=>{
  event.preventDefault();
  location.href='services/#clean'+document.querySelector('#goal').value;
};

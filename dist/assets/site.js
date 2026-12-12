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
  const result=document.querySelector('#result'), copy=document.querySelector('#copy');
  form.oninput=()=>{result.hidden=true; copy.textContent='Copy request'};
  form.onsubmit=e=>{
    e.preventDefault();
    const request=['Hello Pure Quality, please confirm availability and pricing.',fields.service.value,fields.area.value,fields.namedItem('size').value,fields.day.value,fields.notes.value].filter(Boolean).join('\n');
    result.querySelector('pre').textContent=request;
    const send=document.querySelector('#send');
    if(form.dataset.phone){
      send.href='https://wa.me/'+form.dataset.phone+'?text='+encodeURIComponent(request);
      send.hidden=false;
    }
    result.hidden=false;
    result.scrollIntoView({block:'center'});
    copy.focus();
    copy.onclick=async()=>{
      try{await navigator.clipboard.writeText(request);copy.textContent='Copied'}
      catch{window.getSelection().selectAllChildren(result.querySelector('pre'));copy.textContent='Select Copy'}
    };
  };
}
const matchForm=document.querySelector('#match');
if(matchForm)matchForm.onsubmit=event=>{
  event.preventDefault();
  location.href='services/#clean'+document.querySelector('#goal').value;
};

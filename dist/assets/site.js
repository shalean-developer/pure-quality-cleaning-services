const menu = document.querySelector('#menu'), links = document.querySelector('#links');
function toggle(open) {
  links.classList.toggle('open',open);
  menu.setAttribute('aria-expanded',String(open));
}
menu.onclick=()=>toggle(!links.classList.contains('open'));
document.addEventListener('keydown',e=>{
  if(e.key==='Escape' && links.classList.contains('open')) {toggle(false); menu.focus();}
});
// Both forms write a message on this device. The visitor sends it from WhatsApp or email.
const form=document.querySelector('form[data-enquiry]');
if(form){
  const params=new URLSearchParams(location.search), fields=form.elements;
  const labelled=[...form.querySelectorAll('[data-label]')], required=labelled.filter(f=>f.required);
  if(fields.service && /^[0-3]$/.test(params.get('service'))) fields.service.selectedIndex=Number(params.get('service'));
  if(fields.area && params.has('area')) fields.area.focus();
  if(fields.day) fields.day.min=new Date().toLocaleDateString('sv-SE',{timeZone:'Africa/Johannesburg'});
  const result=document.querySelector('#result'), copy=document.querySelector('#copy');
  form.oninput=()=>{result.hidden=true; required.forEach(f=>f.setCustomValidity('')); copy.textContent='Copy message'};
  form.onsubmit=e=>{
    e.preventDefault();
    // "required" accepts spaces, so check the trimmed value too.
    const blank=required.find(f=>!f.value.trim());
    if(blank){blank.setCustomValidity('Please fill in this field.');blank.reportValidity();return;}
    const message=[form.dataset.greeting,'',...labelled.filter(f=>f.value.trim()).map(f=>f.dataset.label+': '+f.value.trim())].join('\n');
    result.querySelector('pre').textContent=message;
    const whatsapp=document.querySelector('#send-whatsapp');
    if(whatsapp) whatsapp.href='https://wa.me/'+form.dataset.phone+'?text='+encodeURIComponent(message);
    // Email bodies need CRLF line breaks.
    document.querySelector('#send-email').href='mailto:'+form.dataset.email+'?subject='+encodeURIComponent(form.dataset.subject)+'&body='+encodeURIComponent(message.replace(/\n/g,'\r\n'));
    result.hidden=false;
    result.scrollIntoView({block:'center'});
    result.focus({preventScroll:true});
    copy.onclick=async()=>{
      try{await navigator.clipboard.writeText(message);copy.textContent='Copied'}
      catch{window.getSelection().selectAllChildren(result.querySelector('pre'));copy.textContent='Selected. Now copy it'}
    };
  };
  form.querySelector('[type=submit]').disabled=false;
}
const matchForm=document.querySelector('#match');
if(matchForm)matchForm.onsubmit=event=>{
  event.preventDefault();
  location.href='services/#clean'+document.querySelector('#goal').value;
};

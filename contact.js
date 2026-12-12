(async () => {
  const slot = document.getElementById('contact-form');
  const url = new URL('/b/pure-quality-cleaning-services/contact',location.origin);
  const abort = new AbortController();
  const timer = setTimeout(() => abort.abort(), 12000);
  try {
    const response = await fetch(url, {headers:{'X-Pure-Quality-Form':'native'},credentials:'same-origin',cache:'no-store',redirect:'error',signal:abort.signal});
    if (!response.ok) return;
    const doc = new DOMParser().parseFromString(await response.text(), 'text/html');
    const form = doc.querySelector('#enquire form');
    if (!form || form.method !== 'post' || form.action !== url.href + '#enquire') return;
    form.querySelector('button').classList.add('btn');
    slot.replaceChildren(form);
  } catch {
    // Leave the direct email option in place.
  } finally {clearTimeout(timer);}
})();

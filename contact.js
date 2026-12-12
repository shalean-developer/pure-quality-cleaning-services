// Keep the native action, field names, validation and session token together.
(async () => {
  const slot = document.getElementById('contact-form');
  const url = new URL(slot.querySelector('a').href);
  if (url.origin !== location.origin) return;
  const abort = new AbortController();
  const timer = setTimeout(() => abort.abort(), 10000);
  try {
    const response = await fetch(url, {credentials:'same-origin',cache:'no-store',redirect:'error',signal:abort.signal});
    if (!response.ok) return;
    const doc = new DOMParser().parseFromString(await response.text(), 'text/html');
    const form = doc.querySelector('#enquire form');
    if (!form || form.method !== 'post' || form.action !== url.origin + url.pathname + '#enquire') return;
    form.querySelector('button').classList.add('btn');
    slot.replaceChildren(form);
  } catch {
    // The direct link stays available when the network or JavaScript is unavailable.
  } finally {clearTimeout(timer);}
})();

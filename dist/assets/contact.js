// Load the FaraiOS enquiry form, with its token, into the branded contact page.
// If anything fails, the email link already on the page stays in place.
(async () => {
  const slot = document.getElementById('contact-form');
  const url = new URL('../contact', document.currentScript.src);
  const abort = new AbortController();
  const timer = setTimeout(() => abort.abort(), 12000);
  try {
    const response = await fetch(url.href + location.search, {headers:{'X-Pure-Quality-Form':'native'},credentials:'same-origin',cache:'no-store',redirect:'error',signal:abort.signal});
    if (!response.ok) return;
    const doc = new DOMParser().parseFromString(await response.text(), 'text/html');
    const form = doc.querySelector('#enquire form');
    // Only accept a form that posts back to this business's own contact address.
    if (!form || form.method !== 'post' || form.getAttribute('action') === null) return;
    const action = new URL(form.getAttribute('action'), url);
    if (action.origin !== url.origin || action.pathname !== url.pathname) return;
    const button = form.querySelector('button');
    button.classList.add('btn');
    // The spam trap is visually hidden. Hide it from screen readers and Tab as well.
    form.querySelectorAll('.spam-field').forEach(trap => {
      trap.setAttribute('aria-hidden', 'true');
      trap.querySelectorAll('input').forEach(input => {input.tabIndex = -1;});
    });
    const message = form.querySelector('textarea');
    try {
      const draft = sessionStorage.getItem('pq-quote');
      if (draft && message && !message.value) {
        message.value = message.maxLength > 0 ? draft.slice(0, message.maxLength) : draft;
      }
    } catch { /* Storage can be blocked. The form still works. */ }
    // One click, one enquiry. Runs after the browser has collected the form data.
    form.addEventListener('submit', () => {
      try {sessionStorage.removeItem('pq-quote');} catch { /* Nothing to clear. */ }
      setTimeout(() => {button.disabled = true;}, 0);
    });
    addEventListener('pageshow', () => {button.disabled = false;});
    slot.replaceChildren(form);
  } catch {
    // Leave the direct email option in place.
  } finally {clearTimeout(timer);}
})();

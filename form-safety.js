(() => {
  'use strict';

  const pending = new WeakSet();

  function showResult(form, ok) {
    const wrapper = form.closest('.w-form');
    if (wrapper) {
      const success = wrapper.querySelector('.w-form-done');
      const failure = wrapper.querySelector('.w-form-fail');
      if (success) success.style.display = ok ? 'block' : 'none';
      if (failure) failure.style.display = ok ? 'none' : 'block';
      if (ok) form.style.display = 'none';
      const message = ok ? success : failure;
      if (message) message.focus();
    } else {
      // Reuse the site's existing messages without adding layout elements.
      window.alert(ok
        ? 'Îți mulțumim pentru interes! Pentru o solicitare imediată, ne poți scrie la office@avantsolutions.ro.'
        : 'A apărut o problemă la trimiterea formularului. Te rugăm să încerci din nou.');
      if (ok) form.reset();
    }
  }

  // Capture before the exported Webflow handlers, including imported footers.
  document.addEventListener('submit', async (event) => {
    const form = event.target;
    if (!(form instanceof HTMLFormElement)) return;
    if (!form.closest('.w-form') && form.id !== 'travelForm') return;
    event.preventDefault();
    event.stopImmediatePropagation();
    if (pending.has(form) || !form.reportValidity()) return;

    const endpoint = new URL(form.getAttribute('action') || '', location.href);
    if (endpoint.origin !== location.origin || endpoint.pathname !== '/api/contact.php') {
      showResult(form, false);
      return;
    }

    const fields = Object.fromEntries(new FormData(form));
    for (const select of form.querySelectorAll('select[name]')) {
      fields[select.name] = select.value ? select.selectedOptions[0].textContent.trim() : '';
    }
    const buttons = [...form.querySelectorAll('button[type="submit"], input[type="submit"]')];
    const disabled = buttons.map(button => button.disabled);
    const controller = new AbortController();
    const timeout = setTimeout(() => controller.abort(), 20000);
    pending.add(form);
    form.setAttribute('aria-busy', 'true');
    buttons.forEach(button => { button.disabled = true; });
    try {
      const response = await fetch(endpoint.href, {
        method: 'POST',
        credentials: 'same-origin',
        headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
        body: JSON.stringify({ kind: form.id === 'email-form' ? 'newsletter' : 'contact', fields }),
        signal: controller.signal,
      });
      const result = await response.json();
      showResult(form, response.ok && result.ok === true);
    } catch {
      showResult(form, false);
    } finally {
      clearTimeout(timeout);
      pending.delete(form);
      form.removeAttribute('aria-busy');
      buttons.forEach((button, index) => { button.disabled = disabled[index]; });
    }
  }, true);
})();

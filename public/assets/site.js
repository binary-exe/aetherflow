// Primary links and content remain available without JavaScript.
const menu = document.querySelector('#menu-button');
const nav = document.querySelector('#nav');
if (menu && nav) {
  const setMenu = open => {
    menu.setAttribute('aria-expanded', String(open));
    nav.classList.toggle('open', open);
  };
  menu.hidden = false;
  nav.classList.add('enhanced');
  menu.addEventListener('click', () => {
    const opening = menu.getAttribute('aria-expanded') !== 'true';
    setMenu(opening);
    if (opening) nav.querySelector('a').focus({preventScroll: true});
  });
  document.addEventListener('click', event => {
    if (!menu.contains(event.target)) setMenu(false);
  });
  document.addEventListener('focusin', event => {
    if (!nav.contains(event.target) && !menu.contains(event.target)) setMenu(false);
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') {
      setMenu(false);
      menu.focus();
    }
  });
}

// Keep submitted source tags on a fixed allowlist.
const lead = document.querySelector('form[name="contact"]');
if (lead) {
  const providers = [
    ['ChatGPT','chatgpt.com','chat.openai.com'], ['Perplexity','perplexity.ai'],
    ['LinkedIn','linkedin.com','lnkd.in'], ['Claude','claude.ai'],
    ['Gemini','gemini.google.com'], ['Copilot','copilot.microsoft.com'],
    ['Google','google.com','google.co.uk','google.de','google.pk','google.com.pk'],
    ['Bing','bing.com'], ['DuckDuckGo','duckduckgo.com'], ['YouTube','youtube.com','youtu.be']
  ];
  const tag = (new URLSearchParams(location.search).get('utm_source') || '').trim().toLowerCase();
  const campaign = providers.find(([name,...hosts]) => name.toLowerCase() === tag || hosts.includes(tag));
  let host = '';
  try { host = new URL(document.referrer).hostname; } catch { /* No usable referrer. */ }
  if ([location.hostname, 'aetherflow.tech', 'www.aetherflow.tech'].includes(host)) host = '';
  const provider = providers.find(([, ...hosts]) => hosts.some(h => host === h || host.endsWith('.' + h)));
  const label = campaign ? campaign[0] + ' (UTM)' : provider ? provider[0] + ' (referrer)' : host ? 'Other referral' : 'Direct or unknown';
  const fields = lead.elements;
  fields.sourceHost.value = host || 'Unavailable';
  fields.detectedSource.value = label;
  try {
    const key = 'af-entry-v2';
    if (host || campaign || !sessionStorage.getItem(key)) {
      sessionStorage.setItem(key, JSON.stringify([fields.page.value, fields.sourceHost.value, label]));
    }
    const entry = JSON.parse(sessionStorage.getItem(key));
    if (Array.isArray(entry) && entry.length === 3 && entry.every(v => typeof v === 'string')) {
      [fields.entryPage.value, fields.sourceHost.value, fields.detectedSource.value] = entry;
    }
  } catch { /* Storage disabled. Keep the current page context. */ }
  lead.addEventListener('formdata', ({formData}) => {
    for (const key of ['company','service','referral']) {
      if (!String(formData.get(key) || '').trim()) formData.delete(key);
    }
  });
}

const demo = document.querySelector('[data-demo]');
if (demo) {
  const cases = [
    ['Can we book a demo for our UK team?', 'Demo request', 'UK sales', 'Create a follow-up task', 'The message asks for a demo. A territory rule assigns the task to UK sales.'],
    ['I already spoke with Taylor yesterday.', 'Existing contact', 'Taylor', 'Keep the current owner', 'The CRM already has an owner. The workflow adds the note and skips reassignment.'],
    ['Can someone help with my account?', 'Unclear request', 'Review queue', 'Ask a person to check', 'The request could be about support or sales. The workflow pauses before it changes the CRM.']
  ];
  const buttons = [...demo.querySelectorAll('button')];
  demo.querySelector('[data-switch]').hidden = false;
  buttons.forEach((button, i) => button.addEventListener('click', () => {
    buttons.forEach(b => b.setAttribute('aria-pressed', String(b === button)));
    demo.querySelectorAll('[data-part]').forEach((part, j) => {part.textContent = cases[i][j]});
    demo.dataset.demo = String(i);
  }));
}

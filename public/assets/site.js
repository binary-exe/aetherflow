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

// First-party lead context. No query strings, cookies, free text or cross-site IDs.
const lead = document.querySelector('form[name="contact"]');
if (lead) {
  const source = document.referrer ? new URL(document.referrer).hostname : '';
  const internal = source === location.hostname;
  const first = internal ? '' : source;
  lead.elements.sourceHost.value = first;
  try {
    if (first || !sessionStorage.getItem('af-page')) {
      sessionStorage.setItem('af-page', lead.elements.page.value);
      sessionStorage.setItem('af-source', first);
    }
    lead.elements.entryPage.value = sessionStorage.getItem('af-page') || lead.elements.page.value;
    lead.elements.sourceHost.value = sessionStorage.getItem('af-source') || '';
  } catch { /* Native form submission works with storage disabled. */ }
  // Netlify handles the POST and success redirect. Never infer delivery from a click.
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

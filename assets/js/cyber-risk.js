(() => {
  const timeline = document.querySelector('[data-cr-timeline]');
  const links = Array.from(timeline.querySelectorAll('[data-cr-phase-link]'));
  const panels = Array.from(timeline.querySelectorAll('[data-cr-phase]'));
  const nav = timeline.querySelector('.cr-phase-nav');

  function showPhase(id) {
    for (const panel of panels) panel.hidden = panel.id !== id;
    for (const link of links) {
      const selected = link.hash === '#' + id;
      link.setAttribute('aria-selected', String(selected));
      link.tabIndex = selected ? 0 : -1;
    }
  }

  nav.setAttribute('role', 'tablist');
  links.forEach((link, index) => {
    const panel = panels[index];
    link.setAttribute('role', 'tab');
    link.setAttribute('aria-controls', panel.id);
    panel.setAttribute('role', 'tabpanel');
    panel.setAttribute('aria-labelledby', link.id);
    panel.tabIndex = 0;

    link.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      showPhase(panel.id);
      history.replaceState(null, '', link.hash);
    });
    link.addEventListener('keydown', event => {
      let next;
      switch (event.key) {
        case 'ArrowLeft': next = (index + links.length - 1) % links.length; break;
        case 'ArrowRight': next = (index + 1) % links.length; break;
        case 'Home': next = 0; break;
        case 'End': next = links.length - 1; break;
        case ' ': next = index; break;
        default: return;
      }
      event.preventDefault();
      links[next].focus();
      links[next].click();
    });
  });
  showPhase(panels[0].id);

  const systems = document.querySelector('[data-cr-systems]');
  const select = systems.querySelector('select');
  const systemPanels = Array.from(systems.querySelectorAll('[data-cr-system]'));
  function showSystem(id) {
    select.value = id;
    for (const panel of systemPanels) panel.hidden = panel.id !== id;
  }
  select.addEventListener('change', () => {
    showSystem(select.value);
    history.replaceState(null, '', '#' + select.value);
  });
  showSystem(select.value);
  systems.querySelector('.cr-picker').hidden = false;

  const matrix = document.querySelector('[data-cr-matrix]');
  const search = matrix.querySelector('input[type="search"]');
  const result = matrix.querySelector('[data-cr-results]');
  const cases = Array.from(matrix.querySelectorAll('.cr-attack'));
  function matchCases() {
    const words = search.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
    let found = 0;
    for (const record of cases) {
      const content = record.textContent.toLowerCase();
      record.hidden = !words.every(word => content.includes(word));
      if (!record.hidden) found += 1;
    }
    result.textContent = found
      ? found + ' of ' + cases.length + ' classes'
      : 'No matching classes. Clear or change the search.';
  }
  search.addEventListener('input', matchCases);
  matchCases();
  matrix.querySelector('.cr-search').hidden = false;

  function revealFragment() {
    const id = location.hash.slice(1);
    const target = id && document.getElementById(id);
    if (!target) return;
    if (panels.includes(target)) showPhase(target.id);
    if (systemPanels.includes(target)) showSystem(target.id);
    if (cases.includes(target)) {
      search.value = '';
      matchCases();
      target.open = true;
    }
    let disclosure = target.closest('details');
    while (disclosure) {
      disclosure.open = true;
      disclosure = disclosure.parentElement.closest('details');
    }
  }
  revealFragment();
  window.addEventListener('hashchange', revealFragment);
})();

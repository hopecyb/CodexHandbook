// Progressive enhancement: section links and all data work without JavaScript.
(() => {
  const nav = document.querySelector('.section-links');
  if (!nav || !('IntersectionObserver' in window)) return;
  const links = [...nav.querySelectorAll('a[href^="#"]')];
  const sections = links.map(link => {
    const target = document.getElementById(link.hash.slice(1));
    return target?.closest('section');
  });
  const visible = new Set();
  const activate = index => links.forEach((link, i) => {
    if (i === index) link.setAttribute('aria-current', 'location');
    else link.removeAttribute('aria-current');
  });
  let observer;
  const observe = () => {
    observer?.disconnect();
    visible.clear();
    const offset = Math.ceil(nav.getBoundingClientRect().height + (matchMedia('(min-width: 1081px)').matches ? 80 : 0));
    observer = new IntersectionObserver(entries => {
      entries.forEach(entry => entry.isIntersecting ? visible.add(entry.target) : visible.delete(entry.target));
      const index = sections.findIndex(section => visible.has(section));
      if (index !== -1) activate(index);
    }, { rootMargin: `-${offset}px 0px -20% 0px` });
    sections.forEach(section => { if (section) observer.observe(section); });
  };
  observe();
  if ('ResizeObserver' in window) new ResizeObserver(observe).observe(nav);
})();

// Sorting/filtering is independent of the section observer. No script is needed
// to read the first five rows, expand all remaining regions, or read chart data.
(() => {
  if (typeof document.querySelectorAll !== 'function') return;
  const root = document.querySelector('[data-regional-root]');
  if (root) {
    const rows = [...root.querySelectorAll('[data-region-row]')];
    const first = root.querySelector('[data-regional-body="first"]');
    const remaining = root.querySelector('[data-regional-body="remaining"]');
    const details = root.querySelector('[data-remaining-details]');
    const label = root.querySelector('[data-remaining-label]');
    const sort = root.querySelector('[data-regional-sort]');
    const filters = [...root.querySelectorAll('[data-continent-filter]')];
    let continent = 'all';
    const render = () => {
      const visible = rows.filter(row => continent === 'all' || row.dataset.continent === continent);
      const numeric = row => row.dataset.price === '' ? null : Number(row.dataset.price);
      visible.sort((a,b) => {
        const av = numeric(a), bv = numeric(b);
        if (av === null) return bv === null ? a.dataset.cc.localeCompare(b.dataset.cc) : 1;
        if (bv === null) return -1;
        return (sort.value === 'desc' ? bv-av : av-bv) || a.dataset.cc.localeCompare(b.dataset.cc);
      });
      rows.forEach(row => { row.hidden = !visible.includes(row); remaining.append(row); });
      visible.forEach((row,i) => (i < 5 ? first : remaining).append(row));
      details.hidden = visible.length <= 5;
      label.textContent = label.dataset.template.replace('{count}',String(Math.max(0,visible.length-5)));
      first.closest('.snapshot-table').hidden = visible.length === 0;
      root.querySelector('[data-no-results]').hidden = visible.length !== 0;
    };
    filters.forEach(button => button.addEventListener('click', () => {
      continent = button.dataset.continentFilter;
      filters.forEach(item => item.setAttribute('aria-pressed',String(item === button)));
      render();
    }));
    sort.addEventListener('change',render);
    root.querySelector('[data-regional-controls]').hidden = false;
    render();
  }
  const ppp = document.querySelector('[data-ppp-root]');
  if (ppp) {
    const filters = [...ppp.querySelectorAll('[data-ppp-filter]')];
    const rows = [...ppp.querySelectorAll('[data-ppp-row]')];
    filters.forEach(button => button.addEventListener('click', () => {
      const continent = button.dataset.pppFilter;
      filters.forEach(item => item.setAttribute('aria-pressed',String(item === button)));
      rows.forEach(row => { row.hidden = continent !== 'all' && row.dataset.continent !== continent; });
    }));
    ppp.querySelector('[data-ppp-controls]').hidden = false;
  }
})();

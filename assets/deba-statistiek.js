(() => {
  'use strict';
  const config = document.currentScript?.dataset;
  const hosts = new Set(['debaschouwkracht.nl', 'www.debaschouwkracht.nl']);
  if (!config || !hosts.has(location.hostname) || document.querySelector('#deba-umami')) return;
  if (!/^[\da-f]{8}(?:-[\da-f]{4}){3}-[\da-f]{12}$/i.test(config.websiteId || '')) return;
  let source;
  try { source = new URL(config.trackerSrc); } catch { return; }
  if (source.protocol !== 'https:' ||
      !(source.hostname === 'umami.is' || source.hostname.endsWith('.umami.is')) ||
      source.username || source.password || source.port || source.search || source.hash ||
      source.pathname !== '/script.js') return;

  const allowsMeasurement = () => {
    if (navigator.globalPrivacyControl === true || [navigator.doNotTrack, window.doNotTrack].includes('1')) return false;
    try {
      return config.requireConsent === 'true'
        ? localStorage.getItem('deba-analytics') === 'allow'
        : localStorage.getItem('deba-analytics') !== 'deny';
    } catch { return false; }
  };
  if (!allowsMeasurement()) return;
  window.debaUmamiBeforeSend = (type, payload) => {
    // Umami uses "event" for pageviews as well, but a pageview does not name a custom event.
    if (!allowsMeasurement() || type !== 'event' || !payload || payload.name) return false;
    const clean = {...payload};
    try {
      const current = new URL(clean.url || location.href, location.origin);
      if (!hosts.has(current.hostname)) return false;
      clean.url = current.pathname;
    } catch { return false; }
    try {
      const ref = new URL(clean.referrer);
      clean.referrer = /^https?:$/.test(ref.protocol) && !hosts.has(ref.hostname) ? ref.origin + '/' : '';
    } catch { clean.referrer = ''; }
    delete clean.data;
    delete clean.id;
    delete clean.distinctId;
    return clean;
  };
  const script = document.createElement('script');
  script.id = 'deba-umami';
  script.async = true;
  script.referrerPolicy = 'no-referrer';
  Object.assign(script.dataset, {
    websiteId: config.websiteId,
    domains: [...hosts].join(','),
    excludeSearch: 'true',
    excludeHash: 'true',
    doNotTrack: 'true',
    performance: 'false',
    errors: 'false',
    fetchCredentials: 'omit',
    beforeSend: 'debaUmamiBeforeSend',
  });
  script.src = source.href;
  document.head.append(script);
})();

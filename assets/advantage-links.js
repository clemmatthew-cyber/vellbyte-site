// Keep only known campaign labels through Vellbyte's practice pages.
// No storage, visitor IDs or requests. Clean visits use the static links.
(() => {
  const query = new URLSearchParams(location.search);
  const fields = ['utm_source', 'utm_medium', 'utm_campaign'];
  if (fields.some(key => query.getAll(key).length !== 1)) return;
  const [source, medium, campaign] = fields.map(key => query.get(key));
  const valid = [
    ['facebook', 'organic_social', ['adv26_16s','adv26_five','adv26_nines','adv26_true']],
    ['youtube', 'organic_social', ['adv26_profile']],
    ['droidgamers', 'referral', ['adv26_droid']],
    ['pocketgamer', 'referral', ['adv26_pocket']]
  ];
  if (!valid.some(([s,m,c]) => source === s && medium === m && c.includes(campaign))) return;
  const known = new URLSearchParams(fields.map(key => [key,query.get(key)]));
  const base = '/apps/the-advantage/';
  const routes = [base, base + 'basic-strategy-quiz/', base + 'hi-lo-practice/'];
  for (const a of document.links) {
    const url = new URL(a.href);
    if (url.origin === location.origin && routes.includes(url.pathname)) {
      url.search = known.toString();
    } else if (url.origin === 'https://play.google.com' && url.pathname === '/store/apps/details'
        && url.searchParams.get('id') === 'com.vellbyte.theadvantage') {
      const label = new URLSearchParams(url.searchParams.get('referrer')).get('utm_content');
      if (!['strategy','count','product','product_footer'].includes(label)) continue;
      const ref = new URLSearchParams(known);
      ref.set('utm_content',label);
      url.searchParams.set('referrer',ref.toString());
    } else continue;
    a.href = url.href;
  }
})();

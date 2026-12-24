// Lexon videot që faqja e hapur e një hashtag-u në TikTok i ka ngarkuar tashmë, dhe i ruan në shfletues.
// Ngjitet një herë te javascript_tool, pastaj në çdo faqe: kryjeMbledh(), në fund: kryjeRreshtat().
// S'del asnjë emër llogarie dhe asnjë tekst: vetëm numra, tema dhe shenja.
localStorage.setItem('kryjeMarket', `
window.kryjeTema = s => {
  const t = s.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g, '');
  const T = [
    ['zanat', /mjesht|hidraul|elektricist|moler|pllak|ndertim|renov|saldi|saldator|punedore|plumb|bojler|keramik|qeramik|knauf|gips|suva|dyer|mobilj|artizan|parket|fasad/],
    ['diaspora', /mergim|diaspor|gurbet|kurbet|vendlindj/],
    ['familje', /\\bn[ea]n[ae]|\\bbab[ai]|familj|gjysh|prind|motra|vllau|vella|\\bmall/],
    ['humor', /humor|skeq|skec|barsolet|qesh|meme|😂|🤣|😅/],
    ['lajme', /lajm|kuvend|qeveri|kurti|minist|polici|news|politik|zgjedhj|deputet|president/],
    ['vende', /prishtin|prizren|tiran|\\bpej|gjakov|drone|travel|visit|bjeshk|rugov|sheshi|durres|saranda/]];
  const m = T.find(x => x[1].test(t));
  return m ? m[0] : 'tjeter';
};
window.kryjeMbledh = () => {
  const a = document.querySelector('a[href*="/video/"]');
  if (!a) return 'BOSH';
  let f = a[Object.keys(a).find(x => x.startsWith('__reactFiber'))], raw;
  for (let d = 0; d < 60 && f && !raw; d++, f = f.return) {
    let h = f.memoizedState, i = 0;
    while (h && typeof h == 'object' && i++ < 20) {
      const r = h.memoizedState && h.memoizedState.current && h.memoizedState.current.raw;
      if (r) { raw = r; break; }
      h = h.next;
    }
  }
  if (!raw) return 'PA TE DHENA';
  const all = JSON.parse(localStorage.getItem('kryjeVideot') || '{}');
  const today = new Date().toISOString().slice(0, 10);
  let n = 0;
  for (const i of Object.values(raw)) {
    const s = i.desc || '';
    if (i.textLanguage != 'sq' && !/kosov|shqip|mergimtar|alban|prishtin|prizren|tiran|mjesht/i.test(s)) continue;
    const fl = [[/\\?/, 'P'], [/€|\\beuro\\b|\\d ?lek/i, 'C'], [/d[eë]rgo|send|\\btag|\\bndaje|share/i, 'D'], [/\\+?38[36]|\\b04[3-9]\\d|\\b06[7-9]\\d/, 'T']]
      .filter(x => x[0].test(s)).map(x => x[1]).join('') + (i.isAd ? 'R' : '') + (i.AIGCDescription ? 'A' : '') + (i.imagePost ? 'F' : '');
    all[i.id] = [i.id, today, new Date(i.createTime * 1000).toISOString().slice(0, 10), i.video.duration, i.authorStats.followerCount,
      i.stats.playCount, i.stats.diggCount, i.stats.commentCount, i.stats.shareCount, +i.stats.collectCount, kryjeTema(s), fl || '-', s.slice(0, 160)];
    n++;
  }
  localStorage.setItem('kryjeVideot', JSON.stringify(all));
  return location.pathname + ' ' + n + ' / ' + Object.keys(all).length;
};
window.kryjeRreshtat = (nga = 0, deri = 1e9) =>
  Object.values(JSON.parse(localStorage.getItem('kryjeVideot') || '{}')).slice(nga, deri).map(r => r.slice(0, 12).join(',')).join('\\n');
`);
eval(localStorage.getItem('kryjeMarket')); kryjeMbledh();

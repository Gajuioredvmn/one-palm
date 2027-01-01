// 短招題沿用原有書體，避開畫面中央、招架提示與操作區。
let mark, last = -Infinity;
export function moveTitle(mv, p) {
  if (!mv?.nm || !p?.on || document.body.dataset.m !== 'fight') return;
  const now = performance.now();
  if (now - last < 740) return;
  last = now;
  if (!mark) {
    mark = document.createElement('div');
    mark.id = 'stroke-name';
    document.getElementById('ui').append(mark);
  }
  mark.textContent = mv.nm;
  mark.className = p.k === 'boy' || p.k === 'lai' ? 'ours' : 'theirs';
  for (const a of mark.getAnimations()) a.cancel();
  mark.animate([
    { opacity: 0, transform: 'translateY(-.24em)' },
    { opacity: 1, transform: 'none', offset: .12 },
    { opacity: 1, transform: 'none', offset: .71 },
    { opacity: 0, transform: 'translateY(.12em)' },
  ], { duration: 1050, easing: 'linear' });
}

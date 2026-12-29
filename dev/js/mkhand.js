import * as THREE from 'three'; import { shapes, blendShape, formProfile, skinForAge } from 'whorl-hand/baker'; import { solveForm, bakeForGame, gameGLB } from 'whorl-hand/game'; import { addWhorl } from 'whorl-three';
window.mk = async (o) => {
  const log = window.LOG = []; const t0 = performance.now(), L = s => log.push(((performance.now() - t0) / 1000).toFixed(1) + 's ' + s);
  const shape = { ...blendShape(shapes.standard, o.blend, o.age), ...o.shape }, profile = formProfile(shape, { print: o.print, skin: o.color }), settings = { shape, side: 'right', pose: 'open', color: o.color, print: o.print, age: o.age }; L('shape ' + JSON.stringify(shape));
  const solved = solveForm({ profile, side: 'right' }); L('solved v' + solved.buffers.position.length / 3 + ' t' + solved.buffers.index.length / 3);
  const cv = document.createElement('canvas'); const renderer = new THREE.WebGLRenderer({ canvas: cv, antialias: false });
  const atlas = await bakeForGame(solved, settings, renderer, { addWhorl, size: o.size, progress: s => L(String(s)) }), out = [];
  for (const tr of [o.tris, 1e7]) { const { bytes, metrics } = await gameGLB(solved, atlas, { level: 'close', triangles: tr, pose: 'open', animations: false }); L(JSON.stringify(metrics)); let s = ''; for (let i = 0; i < bytes.length; i += 32768) s += String.fromCharCode(...bytes.subarray(i, i + 32768)); out.push(btoa(s)); }
  return out;
};
window.ready = 1;

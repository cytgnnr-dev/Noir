import * as THREE from '../node_modules/three/build/three.module.js';

// ---------- helpers ----------
const mats = {};
export function mat(color, opts = {}) {
  const key = color + JSON.stringify(opts);
  if (!opts.unique && mats[key]) return mats[key];
  const { unique, ...rest } = opts;
  const m = new THREE.MeshLambertMaterial({ color, flatShading: true, ...rest });
  if (!opts.unique) mats[key] = m;
  return m;
}
const icoGeo = new THREE.IcosahedronGeometry(1, 1);
const icoGeo0 = new THREE.IcosahedronGeometry(1, 0);
const boxGeo = new THREE.BoxGeometry(1, 1, 1);
export function ico(color, s, p, opts = {}) {
  const m = new THREE.Mesh(opts.detail0 ? icoGeo0 : icoGeo, opts.material || mat(color, opts.unique ? { unique: true } : {}));
  m.scale.set(...s); m.position.set(...p);
  return m;
}
export function box(color, s, p, opts = {}) {
  const m = new THREE.Mesh(boxGeo, opts.material || mat(color, opts.unique ? { unique: true } : {}));
  m.scale.set(...s); m.position.set(...p);
  return m;
}
function cyl(color, rt, rb, h, seg, p, opts = {}) {
  const m = new THREE.Mesh(new THREE.CylinderGeometry(rt, rb, h, seg, 1, !!opts.open), opts.material || mat(color, opts.side ? { side: opts.side } : {}));
  m.position.set(...p);
  return m;
}
function cone(color, r, h, seg, p) {
  const m = new THREE.Mesh(new THREE.ConeGeometry(r, h, seg), mat(color));
  m.position.set(...p);
  return m;
}

// ---------- crocodile ----------
export const CROC_GREEN = new THREE.Color('#79b94a');
export const CROC_DARK = new THREE.Color('#4f8b34');
export const CROC_RED = new THREE.Color('#e0412e');
export const CROC_RED_DARK = new THREE.Color('#a8261b');

export function buildCroc() {
  const g = new THREE.Group();
  const green = mat('#79b94a', { unique: true });
  const dark = mat('#4f8b34', { unique: true });
  const belly = mat('#e6e8a4', { unique: true });
  const C = { root: g, green, dark, belly };

  const bodyG = new THREE.Group(); g.add(bodyG); C.body = bodyG;
  bodyG.add(ico(0, [0.62, 0.42, 0.85], [0, 0.45, 0], { material: green }));
  const bellyMesh = ico(0, [0.5, 0.33, 0.72], [0, 0.36, 0.1], { material: belly });
  bodyG.add(bellyMesh); C.bellyMesh = bellyMesh;
  // back scutes
  for (let row = 0; row < 4; row++) for (const sx of [-1, 1]) {
    const c = new THREE.Mesh(new THREE.ConeGeometry(0.07, 0.13, 4), dark);
    c.position.set(sx * 0.17, 0.86 - row * 0.02, 0.35 - row * 0.28);
    bodyG.add(c);
  }
  // legs
  C.legs = [];
  for (const [x, z] of [[-0.52, 0.42], [0.52, 0.42], [-0.5, -0.42], [0.5, -0.42]]) {
    const leg = new THREE.Group(); leg.position.set(x, 0.3, z);
    leg.add(ico(0, [0.17, 0.2, 0.19], [0, -0.08, 0], { material: green }));
    leg.add(box(0, [0.24, 0.08, 0.28], [x > 0 ? 0.04 : -0.04, -0.25, 0.06], { material: dark }));
    // claws
    for (const cx of [-0.07, 0, 0.07]) leg.add(box('#f3f0dc', [0.035, 0.035, 0.06], [cx + (x > 0 ? 0.04 : -0.04), -0.27, 0.22]));
    g.add(leg); C.legs.push(leg);
  }
  // tail
  const tail = new THREE.Group(); tail.position.set(0, 0.36, -0.75); g.add(tail); C.tail = tail;
  let tz = 0; const segs = [[0.34, 0.26, 0.42], [0.25, 0.19, 0.36], [0.17, 0.13, 0.32], [0.1, 0.08, 0.26]];
  C.tailSegs = [];
  let parent = tail;
  segs.forEach((s, i) => {
    const seg = new THREE.Group(); seg.position.set(0, -0.02, i === 0 ? 0 : -segs[i - 1][2] * 1.25); parent.add(seg);
    seg.add(ico(0, s, [0, 0, -s[2] * 0.6], { material: green }));
    const sp = new THREE.Mesh(new THREE.ConeGeometry(0.05, 0.1, 4), dark); sp.position.set(0, s[1] * 0.95, -s[2] * 0.6); seg.add(sp);
    C.tailSegs.push(seg); parent = seg;
  });

  // head
  const head = new THREE.Group(); head.position.set(0, 0.66, 0.72); g.add(head); C.head = head;
  head.add(ico(0, [0.5, 0.36, 0.46], [0, 0.05, 0], { material: green }));
  // collar (Jamaica colours) + bell
  const collar = new THREE.Group(); collar.position.set(0, -0.12, -0.18); head.add(collar);
  [['#c62828', -0.035], ['#c62828', 0.035]].forEach(([c, dz]) => {
    const t = new THREE.Mesh(new THREE.TorusGeometry(0.4, 0.035, 5, 12), mat(c)); t.scale.set(1, 0.78, 1); t.position.z = dz; collar.add(t);
  });
  const bell = ico('#f2c230', [0.085, 0.085, 0.085], [0, -0.33, 0.08]); collar.add(bell);
  collar.add(box('#7a5a00', [0.05, 0.012, 0.02], [0, -0.35, 0.165]));
  // eye bumps + square eyes
  C.eyes = []; C.lids = []; C.pupils = [];
  for (const sx of [-1, 1]) {
    head.add(ico(0, [0.19, 0.17, 0.18], [sx * 0.22, 0.3, 0.12], { material: green }));
    const eye = new THREE.Group(); eye.position.set(sx * 0.22, 0.31, 0.3); head.add(eye);
    const black = box('#0b0b10', [0.17, 0.19, 0.03], [0, 0, 0]); eye.add(black);
    const hl = box('#ffffff', [0.055, 0.055, 0.012], [0.035, 0.05, 0.02]); eye.add(hl);
    C.pupils.push(hl);
    // eyelid: pivot at top
    const lidPivot = new THREE.Group(); lidPivot.position.set(0, 0.105, 0.03); eye.add(lidPivot);
    const lid = box(0, [0.21, 0.22, 0.03], [0, -0.11, 0], { material: green }); lidPivot.add(lid);
    lidPivot.scale.y = 0.001;
    C.eyes.push(eye); C.lids.push(lidPivot);
  }
  // upper jaw
  const upper = new THREE.Group(); upper.position.set(0, 0.0, 0.22); head.add(upper); C.upper = upper;
  upper.add(ico(0, [0.33, 0.14, 0.5], [0, 0.02, 0.38], { material: green }));
  C.nostrils = [];
  for (const sx of [-1, 1]) {
    const n = ico(0, [0.05, 0.04, 0.05], [sx * 0.09, 0.15, 0.78], { material: dark }); upper.add(n); C.nostrils.push(n);
  }
  // upper teeth (pointing down) along jaw edge
  const toothMat = mat('#ffffff');
  const addTeeth = (grp, y, dir, rx, rz, zc, n) => {
    for (let i = 0; i < n; i++) {
      const a = -Math.PI * 0.42 + (i / (n - 1)) * Math.PI * 0.84;
      const t = new THREE.Mesh(new THREE.ConeGeometry(0.03, 0.075, 4), toothMat);
      t.position.set(Math.sin(a) * rx, y, zc + Math.cos(a) * rz);
      if (dir < 0) t.rotation.x = Math.PI;
      grp.add(t);
    }
  };
  addTeeth(upper, -0.12, -1, 0.3, 0.42, 0.34, 9);
  // lower jaw
  const lower = new THREE.Group(); lower.position.set(0, -0.1, 0.22); head.add(lower); C.lower = lower;
  lower.add(ico(0, [0.3, 0.09, 0.46], [0, -0.02, 0.34], { material: belly }));
  addTeeth(lower, 0.07, 1, 0.26, 0.38, 0.32, 8);
  // mouth interior
  C.mouthIn = ico('#5c1626', [0.26, 0.1, 0.4], [0, -0.04, 0.5]); head.add(C.mouthIn);
  C.tongue = ico('#e2788c', [0.16, 0.04, 0.26], [0, -0.1, 0.5]); head.add(C.tongue);

  // steam puffs (nostrils / ears) for the ending
  C.steam = [];
  for (let i = 0; i < 10; i++) {
    const m = new THREE.Mesh(icoGeo0, new THREE.MeshLambertMaterial({ color: '#ffffff', flatShading: true, transparent: true, opacity: 0 }));
    m.visible = false; head.add(m); C.steam.push(m);
  }
  // sparkle (tooth shine)
  const sp = new THREE.Group();
  const spm = new THREE.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: 1 });
  const a1 = new THREE.Mesh(new THREE.PlaneGeometry(0.035, 0.26), spm); sp.add(a1);
  const a2 = a1.clone(); a2.rotation.z = Math.PI / 2; sp.add(a2);
  const a3 = new THREE.Mesh(new THREE.PlaneGeometry(0.02, 0.14), spm); a3.rotation.z = Math.PI / 4; sp.add(a3);
  const a4 = a3.clone(); a4.rotation.z = -Math.PI / 4; sp.add(a4);
  sp.position.set(0.17, -0.12, 0.74); sp.visible = false; head.add(sp); C.sparkle = sp; C.sparkleMat = spm;
  return C;
}

export function resetCroc(C) {
  C.root.position.set(0, 0, 0); C.root.rotation.set(0, 0, 0); C.root.scale.setScalar(1);
  C.body.scale.set(1, 1, 1); C.bellyMesh.scale.set(0.5, 0.33, 0.72); C.bellyMesh.position.set(0, 0.36, 0.1);
  C.head.position.set(0, 0.66, 0.72); C.head.rotation.set(0, 0, 0);
  C.upper.rotation.set(0, 0, 0); C.lower.rotation.set(0, 0, 0);
  C.lids.forEach(l => (l.scale.y = 0.001));
  C.eyes.forEach(e => e.scale.set(1, 1, 1));
  C.pupils.forEach(p => p.position.set(0.035, 0.05, 0.02));
  C.legs.forEach((l, i) => { l.position.y = 0.3; l.rotation.set(0, 0, 0); });
  C.tail.rotation.set(0, 0, 0);
  C.tailSegs.forEach(s => s.rotation.set(0, 0, 0));
  C.steam.forEach(s => (s.visible = false));
  C.sparkle.visible = false;
  setCrocHeat(C, 0);
}
export function setCrocHeat(C, h) {
  C.green.color.copy(CROC_GREEN).lerp(CROC_RED, h);
  C.dark.color.copy(CROC_DARK).lerp(CROC_RED_DARK, h);
}
export function crocMouth(C, open) { // 0..1
  C.upper.rotation.x = -open * 0.42;
  C.lower.rotation.x = open * 0.3;
}
export function crocLids(C, v) { C.lids.forEach(l => (l.scale.y = Math.max(0.001, v))); }
export function crocLook(C, dx, dy) { C.pupils.forEach(p => p.position.set(0.035 * dx, 0.05 * dy, 0.02)); }

// ---------- Mommy ----------
export function buildMommy() {
  const g = new THREE.Group();
  const skin = mat('#eec3a0');
  const M = { root: g };
  // legs + shoes
  for (const sx of [-1, 1]) {
    g.add(box('#3b2416', [0.32, 1.3, 0.34], [sx * 0.33, 0.65, 0], { material: skin }));
    g.add(box('#f2f2f2', [0.4, 0.22, 0.55], [sx * 0.33, 0.11, 0.08]));
  }
  // dress / body
  M.dress = ico('#2f4a8a', [1.05, 1.45, 0.78], [0, 2.35, 0]); g.add(M.dress);
  g.add(ico('#2f4a8a', [0.95, 0.5, 0.7], [0, 3.35, 0]));
  // apron
  g.add(box('#f4efe2', [0.9, 1.3, 0.05], [0, 2.1, 0.74]));
  g.add(box('#f4efe2', [0.6, 0.5, 0.05], [0, 3.0, 0.62]));
  // neck
  g.add(cyl(0, 0.22, 0.26, 0.5, 7, [0, 3.75, 0.02], { material: skin }));
  // arms (pivot at shoulder)
  M.arms = [];
  for (const sx of [-1, 1]) {
    const arm = new THREE.Group(); arm.position.set(sx * 0.98, 3.45, 0); g.add(arm);
    arm.add(ico('#2f4a8a', [0.28, 0.32, 0.28], [0, -0.05, 0]));
    arm.add(box(0, [0.24, 1.3, 0.26], [0, -0.75, 0], { material: skin }));
    const hand = ico(0, [0.2, 0.22, 0.2], [0, -1.45, 0], { material: skin }); arm.add(hand);
    arm.rotation.z = sx * 0.12;
    M.arms.push(arm);
  }
  // wooden spoon in right hand (arms[1] is +x)
  M.spoon = new THREE.Group(); M.spoon.position.set(0, -1.45, 0.08); M.arms[1].add(M.spoon);
  M.spoon.add(box('#b07a3e', [0.07, 1.1, 0.07], [0, -0.35, 0]));
  M.spoon.add(ico('#b07a3e', [0.13, 0.2, 0.06], [0, -0.95, 0]));
  // scotch bonnet in left hand
  M.pepper = new THREE.Group(); M.pepper.position.set(0, -1.5, 0.22); M.arms[0].add(M.pepper);
  M.pepper.add(ico('#f0461e', [0.2, 0.15, 0.2], [0, 0, 0]));
  M.pepper.add(ico('#ff6a1a', [0.16, 0.1, 0.16], [0, -0.1, 0]));
  M.pepper.add(cyl('#3f8f2a', 0.03, 0.05, 0.14, 5, [0, 0.17, 0]));
  M.pepper.add(ico('#3f8f2a', [0.1, 0.03, 0.1], [0, 0.11, 0]));
  M.pepper.visible = false;

  // head
  const head = new THREE.Group(); head.position.set(0, 4.45, 0.05); g.add(head); M.head = head;
  head.add(ico(0, [0.6, 0.68, 0.56], [0, 0, 0], { material: skin }));
  M.hair = new THREE.Group(); head.add(M.hair);
  // headscarf (platok): red with white polka dots, knot under chin, grey fringe
  const scarf = mat('#d23434');
  M.hair.add(ico('#cfcfcf', [0.46, 0.09, 0.2], [0, 0.4, 0.38]));
  M.hair.add(ico(0, [0.74, 0.6, 0.7], [0, 0.36, -0.08], { material: scarf }));
  for (const sx of [-1, 1]) M.hair.add(ico(0, [0.2, 0.5, 0.5], [sx * 0.56, -0.05, -0.05], { material: scarf }));
  M.hair.add(ico(0, [0.62, 0.18, 0.3], [0, -0.62, 0.05], { material: scarf }));
  M.hair.add(ico(0, [0.13, 0.1, 0.1], [0, -0.68, 0.32], { material: scarf }));
  M.hair.add(ico(0, [0.09, 0.2, 0.05], [-0.07, -0.85, 0.33], { material: scarf }));
  M.hair.add(ico(0, [0.09, 0.2, 0.05], [0.07, -0.85, 0.33], { material: scarf }));
  { const r2 = mulberry(11); for (let i = 0; i < 26; i++) { const th = r2() * Math.PI * 2, ph = r2() * 1.2 - 0.25;
    const d = box('#ffffff', [0.07, 0.07, 0.02], [Math.sin(th) * Math.cos(ph) * 0.74, 0.36 + Math.sin(ph) * 0.6, -0.08 + Math.cos(th) * Math.cos(ph) * 0.7]);
    d.lookAt(d.position.x * 2, (d.position.y - 0.36) * 2 + 0.36, (d.position.z + 0.08) * 2 - 0.08); if (d.position.z > 0.25 && d.position.y < 0.55) continue; M.hair.add(d); } }
  M.bonnet = new THREE.Group(); head.add(M.bonnet);
  M.bonnet.add(ico('#cfcfcf', [0.46, 0.09, 0.2], [0, 0.4, 0.38]));
  M.bonnet.add(ico('#8e5aa8', [0.74, 0.6, 0.7], [0, 0.36, -0.08]));
  for (const sx of [-1, 1]) M.bonnet.add(ico('#8e5aa8', [0.2, 0.5, 0.5], [sx * 0.56, -0.05, -0.05]));
  M.bonnet.add(ico('#8e5aa8', [0.62, 0.18, 0.3], [0, -0.62, 0.05]));
  M.bonnet.add(ico('#8e5aa8', [0.13, 0.1, 0.1], [0, -0.68, 0.32]));
  M.bonnet.visible = false;
  // ears + gold hoops
  for (const sx of [-1, 1]) {
    head.add(ico(0, [0.09, 0.15, 0.08], [sx * 0.58, 0.0, 0], { material: skin }));

  }
  const FZ = 0.54;
  M.eyes = []; M.pupils = []; M.brows = []; M.lids = [];
  for (const sx of [-1, 1]) {
    const eye = new THREE.Group(); eye.position.set(sx * 0.22, 0.1, FZ); head.add(eye);
    eye.add(box('#ffffff', [0.19, 0.18, 0.03], [0, 0, 0]));
    const pupil = box('#0b0b10', [0.085, 0.11, 0.02], [0, -0.01, 0.02]); eye.add(pupil);
    const lidPivot = new THREE.Group(); lidPivot.position.set(0, 0.095, 0.03); eye.add(lidPivot);
    lidPivot.add(box(0, [0.21, 0.2, 0.025], [0, -0.1, 0], { material: skin }));
    lidPivot.scale.y = 0.001;
    const brow = box('#9a9a9a', [0.24, 0.05, 0.03], [sx * 0.22, 0.3, FZ - 0.01]); head.add(brow);
    M.eyes.push(eye); M.pupils.push(pupil); M.brows.push(brow); M.lids.push(lidPivot);
  }
  head.add(ico(0, [0.09, 0.08, 0.07], [0, -0.07, FZ + 0.02], { material: mat('#e0a07c') }));
  // mouth (dark box, can open) + smile corners + teeth
  for (const sx of [-1, 1]) head.add(ico('#f29a9a', [0.09, 0.06, 0.03], [sx * 0.33, -0.14, FZ - 0.04]));
  M.glasses = new THREE.Group(); head.add(M.glasses);
  for (const sx of [-1, 1]) { const f = new THREE.Mesh(new THREE.TorusGeometry(0.135, 0.018, 4, 4), mat('#7a5230')); f.rotation.z = Math.PI / 4; f.position.set(sx * 0.22, 0.1, FZ + 0.05); M.glasses.add(f); }
  M.glasses.add(box('#7a5230', [0.16, 0.025, 0.02], [0, 0.12, FZ + 0.05]));
  M.mouth = box('#6b2228', [0.24, 0.06, 0.03], [0, -0.3, FZ - 0.01]); head.add(M.mouth);
  M.teeth = box('#ffffff', [0.3, 0.05, 0.03], [0, -0.27, FZ]); head.add(M.teeth); M.teeth.visible = false;
  M.smileL = box('#6b2228', [0.09, 0.05, 0.03], [-0.17, -0.25, FZ - 0.02]); head.add(M.smileL);
  M.smileR = box('#6b2228', [0.09, 0.05, 0.03], [0.17, -0.25, FZ - 0.02]); head.add(M.smileR);
  M.smileL.rotation.z = -0.55; M.smileR.rotation.z = 0.55;
  return M;
}
export function resetMommy(M) {
  M.root.rotation.set(0, 0, 0); M.root.visible = true;
  M.head.rotation.set(0, 0, 0);
  M.arms[0].rotation.set(0, 0, -0.12); M.arms[1].rotation.set(0, 0, 0.12);
  M.spoon.visible = false; M.pepper.visible = false;
  M.hair.visible = true; M.bonnet.visible = false;
  M.eyes.forEach(e => e.scale.set(1, 1, 1));
  M.lids.forEach(l => (l.scale.y = 0.001));
  M.pupils.forEach(p => p.position.set(0, -0.01, 0.02));
  M.brows.forEach((b, i) => { b.rotation.z = 0; b.position.y = 0.3; });
  mommyMouth(M, 0, 0);
}
// open: 0..1 (talk/yawn), smile: 0..1
export function mommyMouth(M, open, smile) {
  const w = 0.24 + smile * 0.14 + open * 0.02;
  const h = 0.06 + open * 0.24;
  M.mouth.scale.set(w, h, 0.03);
  M.mouth.position.y = -0.3 - open * 0.08 + smile * 0.02;
  M.smileL.visible = M.smileR.visible = smile > 0.05;
  M.smileL.position.set(-(w / 2 + 0.02), -0.27 + smile * 0.02, 0.53);
  M.smileR.position.set(w / 2 + 0.02, -0.27 + smile * 0.02, 0.53);
  M.teeth.visible = smile > 0.3;
  M.teeth.scale.set(w * 0.92, 0.05, 0.03); M.teeth.position.y = M.mouth.position.y + h / 2 - 0.03;
}
export function mommyLids(M, v) { M.lids.forEach(l => (l.scale.y = Math.max(0.001, v))); }

// ---------- kitchen ----------
export function buildKitchen(scene) {
  const K = {};
  // floor tiles
  const tileA = mat('#f0d9a8'), tileB = mat('#e2c48a');
  for (let x = -7; x < 8; x++) for (let z = -5; z < 9; z++) {
    const t = box(0, [1, 0.1, 1], [x + 0.5, -0.05, z + 0.5], { material: (x + z) & 1 ? tileA : tileB }); scene.add(t);
  }
  // walls
  scene.add(box('#f3e8cf', [16, 9, 0.2], [0, 4.5, -4.1]));
  scene.add(box('#f3e8cf', [0.2, 9, 14], [-7.1, 4.5, 2]));
  scene.add(box('#6cc4b0', [16, 1.0, 0.24], [0, 0.5, -4.0])); // wainscot band
  scene.add(box('#6cc4b0', [0.24, 1.0, 14], [-7.0, 0.5, 2]));
  // counter run
  scene.add(box('#6cc4b0', [6.2, 2.4, 1.6], [2.0, 1.2, -3.2]));
  scene.add(box('#fbf6ea', [6.4, 0.18, 1.8], [2.0, 2.49, -3.15]));
  for (const x of [-0.3, 1.2, 2.8, 4.3]) scene.add(box('#58b19c', [1.25, 1.7, 0.06], [x, 1.15, -2.38]));
  for (const x of [-0.3, 1.2, 2.8, 4.3]) scene.add(box('#f6c400', [0.3, 0.08, 0.08], [x, 1.85, -2.33]));
  // stove top
  scene.add(box('#ffffff', [2.0, 0.12, 1.5], [2.2, 2.62, -3.2]));
  scene.add(box('#2b2b2b', [1.3, 0.05, 0.08], [2.2, 2.69, -2.48]));
  for (const x of [1.7, 2.7]) scene.add(cyl('#333333', 0.38, 0.38, 0.06, 10, [x, 2.7, -3.2]));
  // dutch pot (aluminium) on the left burner
  const pot = new THREE.Group(); pot.position.set(1.7, 2.73, -3.2); scene.add(pot); K.pot = pot;
  const alu = mat('#f3f1ea');
  pot.add(cyl(0, 0.62, 0.52, 0.7, 12, [0, 0.35, 0], { material: mat('#f3f1ea', { side: THREE.DoubleSide }), open: true }));
  { const r3 = mulberry(5); for (let i = 0; i < 12; i++) { const a = (i / 12) * Math.PI * 2; const fl = ico('#d23434', [0.07, 0.07, 0.03], [Math.sin(a) * 0.6, 0.38 + (i % 2) * 0.12, Math.cos(a) * 0.6], { detail0: true }); fl.lookAt(Math.sin(a) * 2, fl.position.y, Math.cos(a) * 2); pot.add(fl); } }
  pot.add(cyl(0, 0.52, 0.52, 0.02, 12, [0, 0.01, 0], { material: alu }));
  { const r = new THREE.Mesh(new THREE.TorusGeometry(0.63, 0.045, 4, 12), alu); r.rotation.x = Math.PI / 2; r.position.y = 0.7; pot.add(r); }
  for (const sx of [-1, 1]) pot.add(box(0, [0.22, 0.08, 0.2], [sx * 0.72, 0.6, 0], { material: alu }));
  // stew surface + chunks
  K.stew = new THREE.Group(); pot.add(K.stew);
  K.stew.add(cyl('#b0213c', 0.58, 0.58, 0.04, 12, [0, 0.6, 0]));
  K.stew.add(ico('#fbf7ee', [0.2, 0.05, 0.18], [0.05, 0.64, 0.05]));
  K.chunks = [];
  const rnd = mulberry(7);
  for (let i = 0; i < 9; i++) {
    const a = rnd() * Math.PI * 2, r = 0.12 + rnd() * 0.36;
    const c = ico(i % 3 === 2 ? '#f2d07a' : (i % 3 === 1 ? '#e8a23a' : '#6e1027'), [0.12, 0.09, 0.11], [Math.cos(a) * r, 0.65, Math.sin(a) * r], { detail0: true });
    c.rotation.set(rnd() * 3, rnd() * 3, rnd() * 3); K.stew.add(c); K.chunks.push(c);
  }
  K.potInside = cyl('#9aa1ab', 0.56, 0.56, 0.02, 12, [0, 0.12, 0]); pot.add(K.potInside); // empty bottom (visible when stew hidden)
  K.potInside.visible = false;
  // lid
  const lid = new THREE.Group(); lid.position.set(0, 0.74, 0); pot.add(lid); K.lid = lid;
  lid.add(cyl(0, 0.5, 0.68, 0.16, 12, [0, 0.08, 0], { material: alu }));
  lid.add(box('#2b2b2b', [0.3, 0.1, 0.1], [0, 0.22, 0]));
  // glow inside pot (for "lift di lid")
  K.glow = new THREE.Mesh(new THREE.CylinderGeometry(0.5, 1.4, 3.0, 12, 1, true), new THREE.MeshBasicMaterial({ color: '#ffe48a', transparent: true, opacity: 0, side: THREE.DoubleSide, depthWrite: false }));
  K.glow.position.set(0, 2.25, 0); pot.add(K.glow);
  // steam
  K.steam = [];
  for (let i = 0; i < 7; i++) {
    const m = new THREE.Mesh(icoGeo0, new THREE.MeshLambertMaterial({ color: '#ffffff', flatShading: true, transparent: true, opacity: 0.0 }));
    pot.add(m); K.steam.push(m);
  }
  // second small pot (rice & peas) on right burner
  const pot2 = new THREE.Group(); pot2.position.set(2.7, 2.73, -3.2); scene.add(pot2);
  pot2.add(cyl('#c62828', 0.42, 0.38, 0.45, 10, [0, 0.22, 0]));
  pot2.add(cyl('#c62828', 0.44, 0.44, 0.06, 10, [0, 0.47, 0]));
  pot2.add(box('#222', [0.16, 0.06, 0.06], [0, 0.53, 0]));
  // range hood
  scene.add(box('#ffffff', [2.2, 0.7, 1.3], [2.2, 6.4, -3.45]));
  // window with curtains
  const win = new THREE.Group(); win.position.set(-2.6, 4.8, -3.98); scene.add(win);
  win.add(box('#ffffff', [2.6, 2.3, 0.1], [0, 0, 0]));
  K.sky = box('#8fd3f4', [2.3, 2.0, 0.1], [0, 0, 0.02], { unique: true }); win.add(K.sky);
  K.sun = ico('#ffd84d', [0.28, 0.28, 0.05], [0.6, 0.45, 0.08], { unique: true }); win.add(K.sun);
  K.moon = ico('#f7f1c8', [0.25, 0.25, 0.05], [-0.55, 0.5, 0.08], { unique: true }); win.add(K.moon); K.moon.visible = false;
  K.hill = ico('#f4f7fb', [1.5, 0.5, 0.05], [0.1, -0.95, 0.07], { unique: true }); win.add(K.hill);
  K.palm = new THREE.Group(); K.palm.position.set(-0.3, -0.85, 0.09); K.palm.scale.setScalar(0.7); win.add(K.palm);
  K.palm.add(box('#b23a2e', [2.3, 0.4, 0.03], [0.35, 0.0, 0]));
  for (let i = 0; i < 9; i++) K.palm.add(box('#b23a2e', [0.1, 0.12, 0.03], [-0.75 + i * 0.27, 0.25, 0]));
  K.palm.add(box('#c0432f', [0.42, 1.0, 0.035], [-0.15, 0.5, 0.005]));
  K.palm.add(box('#e9e2d0', [0.46, 0.06, 0.04], [-0.15, 1.0, 0.006]));
  K.palm.add(box('#c0432f', [0.3, 0.3, 0.035], [-0.15, 1.18, 0.005]));
  K.palm.add(ico('#f7f1c8', [0.09, 0.09, 0.02], [-0.15, 0.7, 0.03]));
  { const sp = new THREE.Mesh(new THREE.ConeGeometry(0.17, 0.5, 4), mat('#3e7a4a')); sp.position.set(-0.15, 1.58, 0); sp.scale.z = 0.15; K.palm.add(sp); }
  { const st = new THREE.Mesh(new THREE.ExtrudeGeometry(starShape(0.08, 0.035), { depth: 0.01, bevelEnabled: false }), mat('#e0412e')); st.position.set(-0.15, 1.9, 0.01); K.palm.add(st); }
  win.add(box('#ffffff', [0.08, 2.0, 0.12], [0, 0, 0.05]));
  win.add(box('#ffffff', [2.3, 0.08, 0.12], [0, 0, 0.05]));
  for (const sx of [-1, 1]) win.add(box('#f7c948', [0.55, 2.6, 0.12], [sx * 1.5, -0.05, 0.15]));
  win.add(box('#f7c948', [3.6, 0.35, 0.14], [0, 1.25, 0.16]));
  // Soviet wall carpet (kovyor)
  const rug = new THREE.Group(); rug.position.set(-4.9, 4.9, -3.97); scene.add(rug);
  rug.add(box('#24346e', [2.5, 1.8, 0.04], [0, 0, 0]));
  rug.add(box('#9b1d20', [2.25, 1.55, 0.04], [0, 0, 0.01]));
  for (const [x, y, sc, c] of [[0, 0, 0.75, '#e0b34a'], [0, 0, 0.45, '#24346e'], [0, 0, 0.2, '#f1e6c8'], [-0.8, 0.48, 0.28, '#e0b34a'], [0.8, 0.48, 0.28, '#e0b34a'], [-0.8, -0.48, 0.28, '#e0b34a'], [0.8, -0.48, 0.28, '#e0b34a']]) {
    const d = box(c, [sc, sc, 0.02], [x, y, 0.03 + sc * 0.001]); d.rotation.z = Math.PI / 4; rug.add(d); }
  for (let i = 0; i < 9; i++) for (const y of [-0.86, 0.86]) rug.add(box('#f1e6c8', [0.06, 0.06, 0.02], [-1.0 + i * 0.25, y, 0.03]));
  // matryoshka on the counter
  const mat2 = new THREE.Group(); mat2.position.set(5.0, 2.58, -3.4); scene.add(mat2);
  mat2.add(ico('#d23434', [0.24, 0.32, 0.22], [0, 0.3, 0])); mat2.add(ico('#d23434', [0.17, 0.17, 0.16], [0, 0.68, 0]));
  mat2.add(ico('#f3d2b8', [0.11, 0.11, 0.05], [0, 0.68, 0.13])); mat2.add(ico('#f6c400', [0.12, 0.14, 0.05], [0, 0.3, 0.2]));
  // wall clock
  const clock = new THREE.Group(); clock.position.set(4.6, 5.6, -3.97); scene.add(clock); K.clock = clock;
  const face = cyl('#ffffff', 0.45, 0.45, 0.08, 12, [0, 0, 0]); face.rotation.x = Math.PI / 2; clock.add(face);
  const rim = new THREE.Mesh(new THREE.TorusGeometry(0.47, 0.06, 5, 12), mat('#c0392b')); clock.add(rim);
  K.hourHand = new THREE.Group(); K.hourHand.position.z = 0.06; clock.add(K.hourHand);
  K.hourHand.add(box('#111', [0.06, 0.25, 0.02], [0, 0.12, 0]));
  K.minHand = new THREE.Group(); K.minHand.position.z = 0.07; clock.add(K.minHand);
  K.minHand.add(box('#111', [0.04, 0.36, 0.02], [0, 0.18, 0]));
  // fridge
  scene.add(box('#f4f4f4', [1.6, 5.2, 1.5], [6.0, 2.6, -3.2]));
  scene.add(box('#d6d6d6', [0.08, 1.2, 0.1], [5.4, 3.6, -2.42]));
  scene.add(box('#d6d6d6', [1.6, 0.05, 0.05], [6.0, 3.0, -2.44]));
  // fruit bowl on counter: ackee-ish & mango
  scene.add(cyl('#d86b2a', 0.45, 0.3, 0.22, 9, [4.4, 2.69, -3.1]));
  scene.add(ico('#ffb22e', [0.18, 0.2, 0.16], [4.3, 2.88, -3.1]));
  scene.add(ico('#e5484d', [0.16, 0.18, 0.15], [4.55, 2.86, -3.0]));
  scene.add(ico('#7cc24a', [0.15, 0.15, 0.15], [4.42, 2.9, -3.3]));
  // door on left wall + light switch
  scene.add(box('#8a5a2b', [0.12, 4.6, 2.2], [-7.0, 2.3, 3.0]));
  scene.add(box('#6e4520', [0.16, 4.8, 0.15], [-6.98, 2.4, 1.85]));
  scene.add(box('#6e4520', [0.16, 4.8, 0.15], [-6.98, 2.4, 4.15]));
  scene.add(ico('#e6b422', [0.08, 0.08, 0.08], [-6.9, 2.3, 2.2]));
  scene.add(box('#ffffff', [0.06, 0.4, 0.28], [-6.98, 3.4, 1.4]));

  // bear's floor cushion (pod) + balalaika
  const pool = new THREE.Group(); pool.position.set(-1.1, 0, 0.5); scene.add(pool); K.pool = pool;
  pool.add(cyl('#9b1d20', 1.25, 1.3, 0.22, 14, [0, 0.11, 0]));
  { const t = new THREE.Mesh(new THREE.TorusGeometry(1.22, 0.07, 5, 14), mat('#e0b34a')); t.rotation.x = Math.PI / 2; t.position.y = 0.23; pool.add(t); }
  for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; const d = box('#e0b34a', [0.16, 0.02, 0.16], [Math.cos(a) * 0.8, 0.23, Math.sin(a) * 0.8]); d.rotation.y = a + Math.PI / 4; pool.add(d); }
  K.duck = new THREE.Group(); K.duck.position.set(1.25, 0.06, 1.0); K.duck.rotation.set(-Math.PI / 2, 0, 0.5); pool.add(K.duck);
  { const bb = new THREE.Mesh(new THREE.ConeGeometry(0.34, 0.5, 3), mat('#d98b3a')); bb.scale.z = 0.25; K.duck.add(bb);
    K.duck.add(box('#7a4a22', [0.06, 0.75, 0.04], [0, 0.6, 0])); K.duck.add(box('#3a2a1a', [0.1, 0.12, 0.05], [0, 0.98, 0]));
    K.duck.add(ico('#3a2a1a', [0.06, 0.06, 0.02], [0, -0.05, 0.09])); }
  // food bowl next to pool, labelled with croc's name
  scene.add(cyl('#e5484d', 0.35, 0.28, 0.18, 10, [0.9, 0.09, 1.6]));
  return K;
}

export function mulberry(a) { return function () { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
export { THREE };

// ---------- bear (Misha) ----------
export const FUR = new THREE.Color('#5a3520');
export const FUR_RED = new THREE.Color('#e0412e');
function starShape(R, r) {
  const s = new THREE.Shape();
  for (let i = 0; i < 10; i++) { const a = Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? r : R; const x = Math.cos(a) * rr, y = Math.sin(a) * rr; i ? s.lineTo(x, y) : s.moveTo(x, y); }
  s.closePath(); return s;
}
export function buildBear() {
  const g = new THREE.Group();
  const fur = mat('#5a3520', { unique: true });
  const jacket = mat('#18181b'), stripe = mat('#f2f2f2'), hat = mat('#1f1f22');
  const B = { root: g, fur };
  // hips pivot group (everything above legs)
  const body = new THREE.Group(); body.position.set(0, 0.62, 0); g.add(body); B.body = body;
  B.torso = ico(0, [0.52, 0.56, 0.44], [0, 0.42, 0], { material: jacket }); body.add(B.torso);
  B.bellyMesh = B.torso;
  // zipper + collar
  body.add(box(0, [0.035, 0.72, 0.03], [0, 0.48, 0.43], { material: stripe }));
  const collar = new THREE.Mesh(new THREE.TorusGeometry(0.3, 0.07, 5, 12), jacket); collar.rotation.x = Math.PI / 2; collar.position.set(0, 0.93, 0.02); body.add(collar);
  body.add(box(0, [0.62, 0.05, 0.46], [0, 0.04, 0], { material: stripe })); // waistband
  // legs (pivot at hip, hanging down)
  B.legs = [];
  for (const sx of [-1, 1]) {
    const leg = new THREE.Group(); leg.position.set(sx * 0.25, 0.62, 0.02); g.add(leg);
    leg.add(ico(0, [0.19, 0.3, 0.19], [0, -0.24, 0], { material: jacket }));
    leg.add(box(0, [0.03, 0.42, 0.04], [sx * 0.185, -0.26, 0], { material: stripe }));
    leg.add(box(0, [0.03, 0.42, 0.04], [sx * 0.185, -0.26, 0.06], { material: stripe }));
    leg.add(ico(0, [0.17, 0.12, 0.22], [0, -0.53, 0.07], { material: fur }));
    leg.add(ico('#c9a27c', [0.1, 0.02, 0.1], [0, -0.43, 0.3]).rotateX(Math.PI / 2)); // paw pad (shows when seated)
    g.add(leg); B.legs.push(leg);
  }
  // arms (pivot at shoulder)
  B.arms = [];
  for (const sx of [-1, 1]) {
    const arm = new THREE.Group(); arm.position.set(sx * 0.48, 0.78, 0); body.add(arm);
    arm.add(ico(0, [0.15, 0.34, 0.15], [0, -0.26, 0], { material: jacket }));
    arm.add(box(0, [0.03, 0.5, 0.035], [sx * 0.14, -0.26, -0.03], { material: stripe }));
    arm.add(box(0, [0.03, 0.5, 0.035], [sx * 0.14, -0.26, 0.03], { material: stripe }));
    arm.add(ico(0, [0.13, 0.13, 0.13], [0, -0.62, 0.02], { material: fur }));
    arm.rotation.z = sx * 0.16;
    B.arms.push(arm);
  }
  // head
  const head = new THREE.Group(); head.position.set(0, 1.28, 0.04); body.add(head); B.head = head;
  head.add(ico(0, [0.5, 0.45, 0.42], [0, 0, 0], { material: fur }));
  head.add(ico(0, [0.22, 0.14, 0.12], [0, -0.14, 0.33], { material: fur })); // snout
  const nose = new THREE.Mesh(new THREE.ConeGeometry(0.075, 0.07, 3), mat('#120a06')); nose.rotation.set(Math.PI / 2, 0, Math.PI); nose.rotation.order = 'XZY';
  nose.position.set(0, -0.06, 0.455); nose.scale.set(1, 1, 0.6); head.add(nose);
  head.add(box('#120a06', [0.02, 0.07, 0.02], [0, -0.13, 0.452]));
  // mouth (dark box grows when open) + teeth + tongue
  B.mouth = new THREE.Group(); B.mouth.position.set(0, -0.19, 0.44); head.add(B.mouth);
  B.mouthIn = box('#2a0c0c', [0.2, 0.022, 0.03], [0, 0, 0]); B.mouth.add(B.mouthIn);
  B.teeth = box('#ffffff', [0.17, 0.04, 0.034], [0, 0, 0.003]); B.mouth.add(B.teeth); B.teeth.visible = false;
  B.tongue = box('#e2788c', [0.12, 0.04, 0.034], [0, 0, 0.002]); B.mouth.add(B.tongue); B.tongue.visible = false;
  B.corners = [];
  for (const sx of [-1, 1]) { const c = box('#2a0c0c', [0.06, 0.02, 0.03], [sx * 0.12, 0, 0]); B.mouth.add(c); B.corners.push(c); }
  // eyes: white rect, black square pupil, heavy lid (deadpan)
  B.eyes = []; B.lids = []; B.pupils = [];
  for (const sx of [-1, 1]) {
    const eye = new THREE.Group(); eye.position.set(sx * 0.18, 0.06, 0.4); eye.rotation.y = sx * 0.22; head.add(eye);
    eye.add(box('#ffffff', [0.18, 0.13, 0.03], [0, 0, 0]));
    const p = box('#0b0b10', [0.085, 0.095, 0.02], [0, -0.01, 0.012]); eye.add(p); B.pupils.push(p);
    const lidPivot = new THREE.Group(); lidPivot.position.set(0, 0.07, 0.025); eye.add(lidPivot);
    lidPivot.add(box(0, [0.2, 0.15, 0.03], [0, -0.075, 0], { material: fur }));
    B.eyes.push(eye); B.lids.push(lidPivot);
  }
  // ushanka
  const ush = new THREE.Group(); ush.position.set(0, 0.26, -0.02); head.add(ush); B.hat = ush;
  ush.add(ico(0, [0.53, 0.25, 0.46], [0, 0.1, 0], { material: hat }));
  const flap = ico(0, [0.56, 0.17, 0.12], [0, 0.0, 0.36], { material: hat }); ush.add(flap);
  for (const sx of [-1, 1]) {
    const ear = ico(0, [0.13, 0.34, 0.3], [sx * 0.52, -0.33, -0.02], { material: hat }); ear.rotation.z = sx * 0.12; ush.add(ear);
  }
  ush.add(ico(0, [0.44, 0.16, 0.26], [0, -0.02, -0.32], { material: hat }));
  const star = new THREE.Mesh(new THREE.ExtrudeGeometry(starShape(0.1, 0.042), { depth: 0.02, bevelEnabled: false }), mat('#c62828'));
  star.position.set(0, 0.02, 0.475); ush.add(star);
  const sickle = new THREE.Mesh(new THREE.TorusGeometry(0.03, 0.007, 3, 8, Math.PI * 1.3), mat('#f2c230')); sickle.position.set(0.003, 0.016, 0.497); sickle.rotation.z = -0.6; ush.add(sickle);
  const hammer = box('#f2c230', [0.012, 0.055, 0.008], [0, 0.015, 0.498]); hammer.rotation.z = 0.7; ush.add(hammer);
  // cigarette (mouth corner) + ember
  B.cig = new THREE.Group(); B.cig.position.set(0.11, -0.19, 0.44); B.cig.rotation.set(0.15, -0.6, -0.12); head.add(B.cig);
  const stick = new THREE.Mesh(new THREE.CylinderGeometry(0.017, 0.017, 0.22, 6), mat('#f6f2ea')); stick.rotation.x = Math.PI / 2; stick.position.z = 0.1; B.cig.add(stick);
  const filt = new THREE.Mesh(new THREE.CylinderGeometry(0.018, 0.018, 0.05, 6), mat('#e0a05a')); filt.rotation.x = Math.PI / 2; filt.position.z = 0.0; B.cig.add(filt);
  B.ember = new THREE.Mesh(new THREE.CylinderGeometry(0.018, 0.018, 0.025, 6), new THREE.MeshBasicMaterial({ color: '#ff5a1a' })); B.ember.rotation.x = Math.PI / 2; B.ember.position.z = 0.222; B.cig.add(B.ember);
  // smoke/steam puffs (head space)
  B.steam = [];
  for (let i = 0; i < 10; i++) {
    const m = new THREE.Mesh(icoGeo0, new THREE.MeshLambertMaterial({ color: '#ffffff', flatShading: true, transparent: true, opacity: 0 }));
    m.visible = false; head.add(m); B.steam.push(m);
  }
  // sparkle
  const sp = new THREE.Group();
  const spm = new THREE.MeshBasicMaterial({ color: '#ffffff' });
  const a1 = new THREE.Mesh(new THREE.PlaneGeometry(0.03, 0.22), spm); sp.add(a1);
  const a2 = a1.clone(); a2.rotation.z = Math.PI / 2; sp.add(a2);
  const a3 = new THREE.Mesh(new THREE.PlaneGeometry(0.018, 0.12), spm); a3.rotation.z = Math.PI / 4; sp.add(a3);
  const a4 = a3.clone(); a4.rotation.z = -Math.PI / 4; sp.add(a4);
  sp.position.set(0.16, -0.12, 0.5); sp.scale.setScalar(0.7); sp.visible = false; head.add(sp); B.sparkle = sp;
  return B;
}
export function resetBear(B) {
  B.root.position.set(0, 0, 0); B.root.rotation.set(0, 0, 0); B.root.visible = true;
  B.body.position.set(0, 0.62, 0); B.body.rotation.set(0, 0, 0); B.torso.scale.set(0.52, 0.56, 0.44); B.torso.position.set(0, 0.42, 0);
  B.head.position.set(0, 1.28, 0.04); B.head.rotation.set(0, 0, 0);
  B.arms.forEach((a, i) => { a.rotation.set(0, 0, (i ? 1 : -1) * 0.16); a.position.set((i ? 1 : -1) * 0.48, 0.78, 0); });
  B.legs.forEach((l, i) => { l.rotation.set(0, 0, 0); l.position.set((i ? 1 : -1) * 0.25, 0.62, 0.02); });
  B.eyes.forEach(e => e.scale.set(1, 1, 1));
  bearLids(B, 0.38); bearLook(B, 0, 0); bearMouth(B, 0, 0);
  B.cig.visible = false; B.ember.material.color.set('#ff5a1a');
  B.steam.forEach(s => (s.visible = false)); B.sparkle.visible = false;
  setBearHeat(B, 0);
}
export function setBearHeat(B, h) { B.fur.color.copy(FUR).lerp(FUR_RED, h); }
export function bearMouth(B, open, grin = 0) {
  const o = Math.max(0, open);
  B.mouthIn.scale.set(0.2 + grin * 0.1 + o * 0.02, 0.022 + o * 0.17 + grin * 0.075, 0.03);
  B.mouthIn.position.y = -o * 0.07;
  B.teeth.visible = grin > 0.05 || o > 0.15;
  B.teeth.scale.set(0.17 + grin * 0.09, 0.035 + grin * 0.03, 0.034); B.teeth.position.y = grin > 0.05 ? -0.0 : o * 0.01 - 0.0;
  B.tongue.visible = o > 0.3; B.tongue.position.y = -o * 0.13;
  B.corners.forEach((c, i) => { const sx = i ? 1 : -1; c.visible = grin > 0.05; c.position.set(sx * (0.13 + grin * 0.04), grin * 0.035, 0); c.rotation.z = sx * 0.6 * grin; });
}
export function bearLids(B, v) { B.lids.forEach(l => (l.scale.y = Math.max(0.001, v))); }
export function bearLook(B, dx, dy) { B.pupils.forEach(p => p.position.set(0.035 * dx, -0.01 + 0.02 * dy, 0.012)); }
// seated: legs forward, hips lowered
export function bearSit(B) { B.legs.forEach(l => (l.rotation.x = -Math.PI / 2 + 0.15)); }

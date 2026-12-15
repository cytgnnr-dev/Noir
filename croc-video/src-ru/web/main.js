import { THREE, buildCroc, resetCroc, setCrocHeat, crocMouth, crocLids, crocLook, buildMommy, resetMommy, mommyMouth, mommyLids, buildKitchen, mulberry } from './scene.js';

const W = 1080, H = 1920;
const TL = await (await fetch('timeline.json?' + Date.now())).json();
await document.fonts.load('700 80px Poppins');
await document.fonts.load('800 80px Poppins');

const glCanvas = document.createElement('canvas'); glCanvas.width = W; glCanvas.height = H;
const renderer = new THREE.WebGLRenderer({ canvas: glCanvas, antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H, false);
renderer.outputColorSpace = THREE.SRGBColorSpace;
const out = document.getElementById('out'); out.width = W; out.height = H;
const ctx = out.getContext('2d');

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(45, W / H, 0.05, 100);
const hemi = new THREE.HemisphereLight('#ffffff', '#d9c7a3', 1.9); scene.add(hemi);
const sun = new THREE.DirectionalLight('#ffffff', 1.5); sun.position.set(3, 9, 7); scene.add(sun);
const fill = new THREE.DirectionalLight('#fff3e0', 0.45); fill.position.set(-6, 3, 4); scene.add(fill);
const potLight = new THREE.PointLight('#ffcf5a', 0, 6, 1.5); potLight.position.set(1.7, 4.2, -2.6); scene.add(potLight);

const K = buildKitchen(scene);
const C = buildCroc(); scene.add(C.root);
const M = buildMommy(); scene.add(M.root);
const PEPPER = new THREE.Group(); M.root.add(PEPPER);
{ const jm = new THREE.MeshLambertMaterial({ color: '#dfe9ee', flatShading: true, transparent: true, opacity: 0.55 });
  const jar = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.2, 0.42, 10), jm); PEPPER.add(jar);
  const fillM = new THREE.Mesh(new THREE.CylinderGeometry(0.17, 0.17, 0.08, 10), new THREE.MeshLambertMaterial({ color: '#f1ead2', flatShading: true })); fillM.position.y = -0.17; PEPPER.add(fillM);
  const lidm = new THREE.Mesh(new THREE.CylinderGeometry(0.21, 0.21, 0.08, 10), new THREE.MeshLambertMaterial({ color: '#c62828', flatShading: true })); lidm.position.y = 0.25; PEPPER.add(lidm);
  const lab = new THREE.Mesh(new THREE.CylinderGeometry(0.205, 0.205, 0.16, 10, 1, true), new THREE.MeshLambertMaterial({ color: '#f6c400', flatShading: true })); lab.position.y = 0.02; PEPPER.add(lab); }
PEPPER.scale.setScalar(1.25);

// ---------- utils ----------
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const lerp = (a, b, t) => a + (b - a) * t;
const ease = t => t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
const easeOut = t => 1 - Math.pow(1 - t, 3);
const ramp = (x, a, b) => clamp((x - a) / (b - a));
const v3 = a => new THREE.Vector3(...a);

let LIGHT_MODE = 'day';
function setLighting(mode, k = 1) {
  LIGHT_MODE = mode;
  if (mode === 'day' || mode === 'morning') {
    hemi.color.set(mode === 'morning' ? '#fff4dd' : '#ffffff'); hemi.groundColor.set('#d9c7a3'); hemi.intensity = 1.9;
    sun.color.set(mode === 'morning' ? '#ffe9c2' : '#ffffff'); sun.intensity = 1.5; fill.intensity = 0.45;
    K.sky.material.color.set(mode === 'morning' ? '#ffcf8f' : '#8fd3f4'); K.sun.visible = true; K.moon.visible = false;
    K.sun.position.y = mode === 'morning' ? -0.2 : 0.45;
    K.hill.material.color.set('#f4f7fb');
    scene.background = new THREE.Color('#f3e8cf');
  } else { // night
    hemi.color.set('#b9bcff'); hemi.groundColor.set('#6a63a8'); hemi.intensity = 1.75;
    sun.color.set('#a9b3ff'); sun.intensity = 0.8; fill.intensity = 0.3;
    K.sky.material.color.set('#1d2350'); K.sun.visible = false; K.moon.visible = true;
    K.hill.material.color.set('#c9cdf0');
    scene.background = new THREE.Color('#2a2a50');
  }
}

// ---------- poses ----------
const POOL = new THREE.Vector3(-1.1, 0.12, 0.5);
function crocInPool(rotY = 0.35) { C.root.position.copy(POOL); C.root.rotation.y = rotY; C.legs.forEach(l => (l.visible = false)); }
function crocOnCounter(rotY) { C.legs.forEach(l => (l.visible = true)); C.root.position.set(-0.85, 2.55, -3.05); C.root.rotation.y = rotY; }
function crocOnFloor() { C.legs.forEach(l => (l.visible = true)); }
function breathe(ts, amp = 0.015) { const b = Math.sin(ts * 2.4) * amp; C.body.scale.y = 1 + b; C.head.position.y = 0.66 + b * 0.8; }
function blinkCroc(ts, at = [0.9]) { for (const a of at) { const d = Math.abs(ts - a); if (d < 0.09) crocLids(C, 1 - d / 0.09); } }
function blinkMommy(ts, at = [1.1]) { for (const a of at) { const d = Math.abs(ts - a); if (d < 0.08) mommyLids(M, 1 - d / 0.08); } }
function mommyAtStove() { M.root.position.set(2.0, 0, -1.25); M.root.rotation.y = Math.PI; }
function mommyFacing() { M.root.position.set(2.0, 0, -1.25); M.root.rotation.y = -0.55; }
function tailWag(ts, a = 0.12, f = 1.6) { C.tailSegs.forEach((s, i) => (s.rotation.y = Math.sin(ts * f - i * 0.7) * a)); }
function steamPot(ts, strength = 1, color = '#ffffff') {
  K.steam.forEach((m, i) => {
    const ph = (ts * 0.45 + i / K.steam.length) % 1;
    m.visible = strength > 0;
    m.position.set(Math.sin(i * 2.1 + ts) * 0.25, 0.9 + ph * 1.6, Math.cos(i * 1.3) * 0.2);
    const s = 0.12 + ph * 0.22; m.scale.set(s, s, s);
    m.material.opacity = strength * 0.75 * Math.sin(ph * Math.PI);
    m.material.color.set(color);
  });
}
function crocSteam(ts, k) { // puffs from nostrils / top of head
  C.steam.forEach((m, i) => {
    const ph = (ts * 1.6 + i / C.steam.length) % 1;
    m.visible = k > 0;
    const nost = i % 2 ? 1 : -1;
    if (i < 6) m.position.set(nost * (0.09 + ph * 0.35), 0.1 + ph * 0.35, 1.0 + ph * 0.25);
    else m.position.set(nost * (0.3 + ph * 0.2), 0.45 + ph * 0.6, 0.05);
    const s = (0.05 + ph * 0.14) * (0.6 + k * 0.6); m.scale.set(s, s, s);
    m.material.opacity = k * 0.9 * Math.sin(ph * Math.PI);
  });
}
function mommyTalk(env, la, from = 0, to = 99) {
  if (la < from || la > to) return 0;
  const i = Math.floor(la * TL.fps);
  return env[i] !== undefined ? env[i] : 0;
}

// ---------- camera ----------
function cam(p0, t0, p1, t1, u, fov = 40, shake = 0, ts = 0) {
  const e = ease(clamp(u));
  const p = v3(p0).lerp(v3(p1), e), t = v3(t0).lerp(v3(t1), e);
  if (shake) { p.x += Math.sin(ts * 71) * shake; p.y += Math.cos(ts * 53) * shake; }
  camera.position.copy(p); camera.fov = fov; camera.updateProjectionMatrix(); camera.lookAt(t);
}
// camera relative to an object's local frame (obj faces +z)
function camOn(obj, p0, t0, p1, t1, u, fov = 40, shake = 0, ts = 0) {
  obj.updateMatrixWorld(true);
  const w = a => obj.localToWorld(v3(a)).toArray();
  cam(w(p0), w(t0), w(p1), w(t1), u, fov, shake, ts);
}
const CROC_HEAD_POOL = [-2.15, 0.95, 0.05];

// ---------- shots ----------
// each: (ts, u, la, env, shot) ; ts = seconds into shot, u = 0..1, la = seconds since line start
const SHOTS = {
  l01(ts, u) { // wide: Mommy cooks, croc in pool watching
    setLighting('day'); crocInPool(0.75); mommyAtStove(); breathe(ts); tailWag(ts);
    M.spoon.visible = true; M.arms[1].rotation.set(-1.0 + Math.sin(ts * 5) * 0.15, 0, 0.25 + Math.cos(ts * 5) * 0.12);
    M.root.rotation.y = Math.PI - 0.25;
    steamPot(ts, 1); blinkCroc(ts, [1.6]);
    cam([-0.4, 3.3, 8.8], [0.35, 2.75, -1.0], [-0.35, 3.15, 8.0], [0.35, 2.75, -1.0], u, 54);
  },
  l02(ts, u, la, env, shot) { // Mommy close-up: "Nuh touch it, baby."
    setLighting('day'); mommyFacing(); steamPot(ts, 1);
    M.spoon.visible = true; M.arms[1].rotation.set(-1.25, 0, 0.35);
    M.brows[0].rotation.z = -0.25; M.brows[1].rotation.z = 0.25; M.brows.forEach(b => (b.position.y = 0.27));
    mommyMouth(M, mommyTalk(env, la, shot.split) * 0.8, 0);
    crocInPool(0.75);
    camOn(M.root, [0, 3.85, 3.9], [0, 4.3, 0], [0, 3.95, 3.3], [0, 4.35, 0], u, 40);
  },
  l03(ts, u) { // over-the-shoulder: croc looks at the pot
    setLighting('day'); crocInPool(2.5); breathe(ts); steamPot(ts, 1);
    mommyAtStove(); M.root.position.x = 3.4; M.root.rotation.y = Math.PI + 0.4; M.spoon.visible = true; M.arms[1].rotation.set(-1.0 + Math.sin(ts * 5) * 0.15, 0, 0.25);
    camOn(C.root, [0.25, 0.95, -0.55], [0, 2.25, 4.6], [0.22, 0.95, -0.3], [0, 2.3, 4.6], u, 52);
  },
  l04(ts, u) { // croc front: looks at Mommy
    setLighting('day'); crocInPool(0.75); breathe(ts); tailWag(ts, 0.08);
    const lk = ramp(ts, 0.3, 0.55); crocLook(C, lerp(1, 1.6, lk), lerp(1, 1.5, lk));
    C.head.rotation.y = lk * 0.18; C.head.rotation.x = -lk * 0.08;
    mommyAtStove();
    camOn(C.root, [0, 1.05, 3.6], [0, 0.72, 0.6], [0, 1.0, 3.1], [0, 0.74, 0.6], u, 38);
  },
  l05(ts, u) { // "Mi smile." - big toothy grin + sparkle
    setLighting('day'); crocInPool(0.75); breathe(ts, 0.01);
    const g = easeOut(ramp(ts, 0.35, 0.6)); crocMouth(C, g * 0.22);
    C.head.rotation.y = 0.18; crocLook(C, 1.6, 1.5);
    crocLids(C, g * 0.35);
    const sp = ramp(ts, 0.75, 1.25); C.sparkle.visible = sp > 0 && sp < 1;
    C.sparkle.scale.setScalar(Math.sin(sp * Math.PI) * 1.4 + 0.001); C.sparkle.rotation.z = sp * 1.5;
    camOn(C.root, [0, 1.08, 3.4], [0, 0.82, 0.7], [0, 1.05, 3.0], [0, 0.82, 0.7], u, 36);
  },
  l06(ts, u) { // Mommy squints: doesn't trust the smile
    setLighting('day'); mommyFacing(); steamPot(ts, 1); M.spoon.visible = true; M.arms[1].rotation.set(-0.3, 0, 0.2);
    const sq = easeOut(ramp(ts, 0.15, 0.5));
    mommyLids(M, sq * 0.55);
    M.brows[0].rotation.z = -0.3 * sq; M.brows[1].rotation.z = 0.15 * sq; M.brows[0].position.y = 0.3 - 0.05 * sq;
    M.pupils.forEach(p => (p.position.x = -0.04 * sq));
    M.head.rotation.z = 0.06 * sq; M.head.rotation.y = -0.1 * sq;
    mommyMouth(M, 0, 0); M.mouth.scale.x = 0.18;
    crocInPool(0.75);
    camOn(M.root, [0.15, 4.2, 3.4], [0, 4.4, 0], [0.1, 4.3, 2.75], [0, 4.42, 0], u, 40);
  },
  l07(ts, u) { // Mommy yawns -> going to bed (bonnet on)
    setLighting('day'); mommyFacing(); M.hair.visible = false; M.bonnet.visible = true;
    const y = Math.sin(clamp(ramp(ts, 0.1, 1.5)) * Math.PI);
    mommyMouth(M, y * 1.0, 0); mommyLids(M, 0.15 + y * 0.85);
    M.arms[0].rotation.set(-2.4 * y, 0, -0.5 * y); M.arms[1].rotation.set(-0.2 * y, 0, 0.6 * y);
    M.head.rotation.x = -0.15 * y;
    crocInPool(0.75);
    camOn(M.root, [0, 4.0, 4.0], [0, 4.2, 0], [0, 4.05, 3.5], [0, 4.25, 0], u, 42);
  },
  l08(ts, u, la, env, shot) { // lights off (switch click at end of line)
    const off = ts > shot.lineStart - shot.start + shot.lineDur + 0.02;
    setLighting(off ? 'night' : 'day');
    crocInPool(0.75); M.root.visible = false;
    crocLids(C, off ? 1 : 0); breathe(ts, 0.02);
    cam([-0.9, 2.6, 6.6], [-0.6, 1.9, -1.0], [-0.85, 2.5, 6.0], [-0.6, 1.9, -1.0], u, 50);
  },
  l09(ts, u) { // tiptoe across the floor at night (side view)
    setLighting('night'); M.root.visible = false; crocOnFloor();
    const x = lerp(0.2, 2.2, u);
    C.root.position.set(x, 0.05, 1.6); C.root.rotation.y = Math.PI / 2;
    const step = ts * 7.5;
    C.legs.forEach((l, i) => { const ph = step + (i % 2 ? Math.PI : 0) + (i > 1 ? Math.PI / 2 : 0); l.position.y = 0.3 + Math.max(0, Math.sin(ph)) * 0.14; });
    C.root.position.y += Math.abs(Math.sin(step)) * 0.07;
    C.head.rotation.y = Math.sin(ts * 3.2) * 0.35; // shifty look around
    crocLook(C, Math.sin(ts * 3.2) > 0 ? 1.3 : -1.3, 1.1); tailWag(ts, 0.25, 7.5);
    cam([x + 0.1, 1.5, 7.6], [x + 0.2, 0.7, 1.6], [x + 0.4, 1.45, 7.0], [x + 0.3, 0.7, 1.6], u, 40);
  },

  l10(ts, u, la, env, shot) { // on the counter, snout lifts the lid -> golden glow
    setLighting('night'); M.root.visible = false; crocOnCounter(Math.PI / 2);
    const lift = easeOut(ramp(ts, 0.3, 0.85));
    C.head.rotation.x = -0.35 * lift;
    K.lid.position.set(-0.1 * lift, 0.74 + lift * 0.42, 0); K.lid.rotation.z = -lift * 0.6;
    K.glow.material.opacity = lift * 0.5; potLight.intensity = lift * 6;
    steamPot(ts, lift, '#fff3c4');
    crocLids(C, 0); crocLook(C, 1.2, 1.2);
    cam([-0.1, 3.9, 1.7], [0.55, 3.0, -3.1], [0.05, 3.8, 1.1], [0.6, 3.05, -3.1], u, 44);
  },

  l12(ts, u) { // "Crocodile nuh chew." deadpan close-up on the counter, gulp at start
    setLighting('night'); M.root.visible = false; crocOnCounter(0.55);
    K.lid.position.set(-0.1, 1.16, 0); K.lid.rotation.z = -0.6; K.glow.material.opacity = 0.35; potLight.intensity = 4;
    const gulp = ramp(ts, 0.05, 0.4);
    C.head.position.y = 0.66 + Math.sin(gulp * Math.PI) * 0.06;
    crocLids(C, 0.45); crocLook(C, 0, 0.6); breathe(ts, 0.01);
    camOn(C.root, [0, 1.0, 3.4], [0, 0.76, 0.7], [0, 0.98, 3.0], [0, 0.76, 0.7], u, 36);
  },

  l13(ts, u) { // tips the whole pot into his mouth -> belly inflates
    setLighting('night'); M.root.visible = false; crocOnCounter(0.55);
    potLight.intensity = 3;
    const open = easeOut(ramp(ts, 0.05, 0.3)) * (1 - ramp(ts, 1.3, 1.5));
    crocMouth(C, open); C.head.rotation.x = -0.55 * open;
    const inflate = easeOut(ramp(ts, 1.35, 2.1));
    const bounce = Math.sin(ramp(ts, 2.1, 2.6) * Math.PI) * 0.08;
    C.body.scale.set(1 + inflate * 0.75 + bounce, 1 + inflate * 0.7 - bounce, 1 + inflate * 0.35);
    C.bellyMesh.position.z = 0.1 + inflate * 0.12;
    crocLids(C, open > 0.5 ? 0.7 : 0.3 + inflate * 0.3);
    // pot hovers over the mouth and tips in, chunks fall in
    C.root.updateMatrixWorld(true);
    const tip = easeOut(ramp(ts, 0.15, 0.5));
    const pp = C.root.localToWorld(v3([0, 1.75 + 0.2 * (1 - tip), 1.3]));
    K.pot.position.copy(pp); K.pot.scale.setScalar(0.7); K.pot.rotation.set(0, 0, 0); K.pot.rotateY(C.root.rotation.y); K.pot.rotateX(-0.2 - 2.0 * tip);
    K.lid.visible = false;
    K.chunks.forEach((c, i) => { c.visible = ts < 0.45 + i * 0.09; });
    if (ts > 1.35) K.pot.visible = false;
    camOn(C.root, [1.4, 1.5, 4.0], [0, 1.1, 0.5], [1.2, 1.4, 3.5], [0, 1.05, 0.5], u, 44);
  },

  l14(ts, u) { // back in pool, fat, sleeping; pot lid back on
    setLighting('night'); M.root.visible = false; crocInPool(0.75);
    C.body.scale.set(1.75, 1.7, 1.35); C.bellyMesh.position.z = 0.22;
    breathe(ts, 0.04); C.body.scale.y = 1.7 + Math.sin(ts * 2.4) * 0.06;
    crocLids(C, 1); C.head.position.y = 0.72;
    K.stew.visible = false;
    camOn(C.root, [1.2, 2.2, 4.4], [0, 0.6, 0], [1.0, 2.0, 3.8], [0, 0.6, 0], u, 44);
  },
  l15(ts, u) { // morning: Mommy lifts lid -> empty pot
    setLighting('morning'); M.root.position.set(2.7, 0, -1.3); M.root.rotation.y = Math.PI + 0.45; M.hair.visible = false; M.bonnet.visible = true;
    K.stew.visible = false; K.potInside.visible = true;
    const lift = Math.pow(ramp(ts, 1.15, 1.55), 2);
    K.lid.position.set(0.2 * lift, 0.74 + lift * 4.0, 0.6 * lift); K.lid.rotation.x = lift * 0.5;
    cam([1.45, 6.3, -0.9], [1.7, 2.9, -3.2], [1.5, 6.0, -1.3], [1.7, 2.9, -3.2], u, 40);
  },

  l16(ts, u) { // Mommy looks at croc (bonnet), deadpan stare
    setLighting('morning'); mommyFacing(); M.hair.visible = false; M.bonnet.visible = true;
    mommyLids(M, 0.35); M.pupils.forEach(p => (p.position.x = -0.045));
    M.brows[0].position.y = 0.26; M.brows[1].position.y = 0.26;
    M.brows[0].rotation.z = 0.12; M.brows[1].rotation.z = -0.12;
    M.mouth.scale.x = 0.16;
    K.stew.visible = false; K.potInside.visible = true;
    camOn(M.root, [0, 4.1, 3.6], [0, 4.35, 0], [0, 4.25, 2.6], [0, 4.4, 0], u, 40);
  },
  l17(ts, u, la, env, shot) { // croc fat in pool, shifty: "A di dog, Mommy."
    setLighting('morning'); crocInPool(0.75); M.root.visible = false;
    C.body.scale.set(1.75, 1.7, 1.35); C.bellyMesh.position.z = 0.22; C.head.position.y = 0.72;
    const talk = mommyTalk(env, la, shot.split);
    crocMouth(C, talk * 0.35);
    crocLook(C, Math.sin(ts * 5) > 0 ? -1.4 : 1.4, 1.1); C.head.rotation.y = Math.sin(ts * 5) * 0.08 + 0.1;
    crocLids(C, 0.25);
    camOn(C.root, [0.6, 1.7, 4.6], [0, 0.7, 0.2], [0.5, 1.6, 4.1], [0, 0.72, 0.2], u, 40);
  },
  l18(ts, u, la, env) { // Mommy: "Wi nuh have nuh dog."
    setLighting('morning'); mommyFacing(); M.hair.visible = false; M.bonnet.visible = true;
    mommyLids(M, 0.3); M.pupils.forEach(p => (p.position.x = -0.045));
    M.brows[0].rotation.z = 0.1; M.brows[1].rotation.z = -0.1; M.brows.forEach(b => (b.position.y = 0.26));
    mommyMouth(M, mommyTalk(env, la) * 0.7, 0);
    camOn(M.root, [-0.1, 4.15, 3.3], [0, 4.38, 0], [-0.1, 4.2, 2.9], [0, 4.4, 0], u, 40);
  },
  l19(ts, u, la, env, shot) { // Mommy smiles + holds up a scotch bonnet
    setLighting('morning'); mommyFacing(); M.hair.visible = false; M.bonnet.visible = true;
    const sm = easeOut(ramp(la, 0.1, 0.5));
    const qStart = shot.split;
    mommyMouth(M, mommyTalk(env, la, qStart) * 0.5, sm);
    mommyLids(M, 0.25 * sm); M.brows.forEach(b => (b.position.y = 0.32));
    const raise = easeOut(ramp(la, qStart - 0.25, qStart + 0.15));
    M.arms[0].rotation.set(-0.5 * raise, 0, -0.12 - 2.4 * raise);
    PEPPER.visible = raise > 0;
    PEPPER.position.set(-0.72, lerp(2.7, 3.78, raise), 0.9); PEPPER.rotation.set(0.2, ts * 1.3, 0.15);
    camOn(M.root, [0.0, 4.05, 4.2], [-0.15, 4.25, 0], [-0.05, 4.12, 3.55], [-0.15, 4.3, 0], u, 42);
  },

  l20(ts, u, la, env, shot) { // BOMBOCLAAT: heat, eyes pop, steam
    setLighting('morning'); crocInPool(0.75); M.root.visible = false;
    C.body.scale.set(1.75, 1.7, 1.35); C.bellyMesh.position.z = 0.22; C.head.position.y = 0.72;
    const heat = easeOut(ramp(ts, 0.0, 0.55));
    setCrocHeat(C, heat);
    const pop = easeOut(ramp(ts, 0.45, 0.6));
    C.eyes.forEach(e => e.scale.set(1 + pop * 0.6, 1 + pop * 0.7, 1));
    crocLook(C, 0, 0.3);
    const shout = la > 0 ? Math.max(0.75, mommyTalk(env, la)) : 0;
    const op = Math.min(1, shout * 0.9 + (la > shot.lineDur ? 0.75 : 0));
    C.upper.rotation.x = -0.12 * op; C.lower.rotation.x = 0.5 * op;
    crocSteam(ts, heat);
    const sh = ts > shot.lineStart - shot.start - 0.05 ? 0.035 * (1 - ramp(ts, 1.6, 3.0)) : 0;
    camOn(C.root, [0, 1.22, 3.6], [0, 0.8, 0.6], [0, 1.18, 3.05], [0, 0.82, 0.6], clamp(u * 2.5), 36, sh, ts);
  },
};

function resetWorld() {
  resetCroc(C); resetMommy(M); setCrocHeat(C, 0);
  C.legs.forEach(l => (l.visible = true));
  K.pot.visible = true; K.pot.position.set(1.7, 2.73, -3.2); K.pot.rotation.set(0, 0, 0); K.pot.scale.setScalar(1);
  K.lid.visible = true; K.lid.position.set(0, 0.74, 0); K.lid.rotation.set(0, 0, 0);
  K.stew.visible = true; K.potInside.visible = false; K.chunks.forEach(c => (c.visible = true));
  K.glow.material.opacity = 0; potLight.intensity = 0;
  K.steam.forEach(s => (s.visible = false));
  PEPPER.visible = false;
}

// ---------- captions ----------
const CAP = { size: 0, yellowSize: 0 };
(function calibrate() {
  // original: "Mi look pon Mommy." spans 567/720 of frame width
  let s = 40; ctx.font = `700 ${s}px Poppins`;
  const target = 567 / 720 * W;
  s = s * target / ctx.measureText('Mi look pon Mommy.').width;
  CAP.size = Math.round(s);
  ctx.font = `800 100px Poppins`;
  CAP.yellowSize = Math.round(100 * (703 / 720 * W) / ctx.measureText('BOMBOCLAAT!').width);
})();
function wrap(text, maxW) {
  const words = text.split(' '); const lines = []; let cur = '';
  for (const w of words) { const t = cur ? cur + ' ' + w : w; if (ctx.measureText(t).width > maxW && cur) { lines.push(cur); cur = w; } else cur = t; }
  if (cur) lines.push(cur);
  // balance two lines
  return lines;
}
function drawCaption(text, yellow, pop) {
  ctx.save();
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
  if (yellow) {
    ctx.font = `800 ${CAP.yellowSize}px Poppins`;
    { const k = Math.min(1.7, (W * 0.78) / ctx.measureText(text).width); if (k > 1) ctx.font = `800 ${Math.round(CAP.yellowSize * k)}px Poppins`; }
    const s = 0.6 + 0.4 * easeOut(clamp(pop)) + Math.sin(clamp(pop) * Math.PI) * 0.12;
    ctx.translate(W / 2, H * 0.668); ctx.scale(s, s);
    ctx.lineWidth = 13; ctx.strokeStyle = '#000'; ctx.strokeText(text, 0, 0);
    ctx.fillStyle = '#fdd500'; ctx.fillText(text, 0, 0);
  } else {
    ctx.font = `700 ${CAP.size}px Poppins`;
    const lines = wrap(text, W * 0.8);
    const lh = CAP.size * 1.02;
    const y0 = H * 0.666 - (lines.length - 1) * lh / 2;
    lines.forEach((l, i) => {
      const y = y0 + i * lh;
      ctx.shadowColor = 'rgba(0,0,0,0.35)'; ctx.shadowBlur = 6; ctx.shadowOffsetY = 3;
      ctx.lineWidth = 7; ctx.strokeStyle = '#000'; ctx.strokeText(l, W / 2, y);
      ctx.shadowColor = 'transparent';
      ctx.fillStyle = '#fff'; ctx.fillText(l, W / 2, y);
    });
  }
  ctx.restore();
}

// ---------- frame ----------
window.TL = TL;
window.renderAt = function (t, opts = {}) {
  let shot = TL.shots.find(s => t >= s.start && t < s.start + s.dur) || TL.shots[TL.shots.length - 1];
  const ts = t - shot.start, u = clamp(ts / shot.dur), la = t - shot.lineStart;
  resetWorld();
  // clock hands spin a bit
  K.minHand.rotation.z = -t * 0.8; K.hourHand.rotation.z = -t * 0.07;
  SHOTS[shot.id](ts, u, la, shot.env, shot);
  renderer.render(scene, camera);
  ctx.drawImage(glCanvas, 0, 0);
  if (LIGHT_MODE === 'night') { ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = '#d2d3f7'; ctx.fillRect(0, 0, W, H); ctx.restore(); }
  let cap = shot.caption;
  if (shot.caps) for (const [at, c] of shot.caps) if (la >= at) cap = c;
  if (!opts.noCaption && !(shot.id === 'l20' && la < 0)) drawCaption(cap, shot.id === 'l20', la / 0.18);
  return shot.id;
};
window.grab = (q = 0.92) => out.toDataURL('image/jpeg', q);
window.READY = true;

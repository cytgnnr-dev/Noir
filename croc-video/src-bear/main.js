import { THREE, buildBear, resetBear, setBearHeat, bearMouth, bearLids, bearLook, bearSit, buildMommy, resetMommy, mommyMouth, mommyLids, buildKitchen, mulberry } from './scene.js';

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
const C = buildBear(); scene.add(C.root);
const SPOON = new THREE.Group(); scene.add(SPOON);
{ const wood = new THREE.MeshLambertMaterial({ color: '#b07a3e', flatShading: true });
  const h = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.8, 0.06), wood); h.position.y = 0.25; SPOON.add(h);
  const b = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 1), wood); b.scale.set(0.11, 0.16, 0.05); b.position.y = 0.72; SPOON.add(b); }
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
const CUSH = new THREE.Vector3(-1.1, -0.2, 0.5);
const HEADY = 1.9; // head centre in root-local space
function bearOnCushion(rotY = 0.35) { C.root.position.copy(CUSH); C.root.rotation.y = rotY; bearSit(C); }
function bearOnCounter(rotY, x = 0.6, z = -3.05) { C.root.position.set(x, 2.58, z); C.root.rotation.y = rotY; }
function bearFat(k = 1) {
  C.torso.scale.set(0.52 * (1 + 0.65 * k), 0.56 * (1 + 0.3 * k), 0.44 * (1 + 0.75 * k));
  C.torso.position.set(0, 0.42 + 0.08 * k, 0.12 * k);
  C.arms.forEach((a, i) => (a.position.x = (i ? 1 : -1) * (0.48 + 0.3 * k)));
  C.head.position.y = 1.28 + 0.14 * k;
}
function breathe(ts, amp = 0.012) { const b = Math.sin(ts * 2.4) * amp; C.torso.scale.y *= 1 + b; C.head.position.y += b * 0.6; }
function blinkBear(ts, at = [0.9], base = 0.38) { for (const a of at) { const d = Math.abs(ts - a); if (d < 0.09) bearLids(C, base + (1 - base) * (1 - d / 0.09)); } }
function blinkMommy(ts, at = [1.1]) { for (const a of at) { const d = Math.abs(ts - a); if (d < 0.08) mommyLids(M, 1 - d / 0.08); } }
function mommyAtStove() { M.root.position.set(2.0, 0, -1.25); M.root.rotation.y = Math.PI; }
function mommyFacing() { M.root.position.set(2.0, 0, -1.25); M.root.rotation.y = -0.55; }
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
function smoke(ts, k = 1) { // cigarette smoke curling up from the ember
  C.cig.visible = true;
  C.ember.material.color.set(Math.sin(ts * 3) > 0.6 ? '#ffb02e' : '#ff5a1a');
  C.steam.forEach((m, i) => {
    if (i > 5) { m.visible = false; return; }
    const ph = (ts * 0.5 + i / 6) % 1;
    m.visible = k > 0;
    m.position.set(0.25 + Math.sin(ph * 6 + i) * 0.06 + ph * 0.1, -0.13 + ph * 0.9, 0.6 - ph * 0.15);
    const s = 0.035 + ph * 0.09; m.scale.set(s, s, s);
    m.material.color.set('#c9c9cf'); m.material.opacity = k * 0.7 * Math.sin(ph * Math.PI);
  });
}
function earSteam(ts, k) { // rage steam from the ear flaps + nose
  C.steam.forEach((m, i) => {
    const ph = (ts * 1.6 + i / C.steam.length) % 1;
    m.visible = k > 0;
    const sx = i % 2 ? 1 : -1;
    if (i < 6) m.position.set(sx * (0.55 + ph * 0.35), 0.15 + ph * 0.7, 0.0);
    else m.position.set(sx * (0.06 + ph * 0.3), -0.08 + ph * 0.25, 0.5 + ph * 0.3);
    const s = (0.06 + ph * 0.16) * (0.6 + k * 0.6); m.scale.set(s, s, s);
    m.material.color.set('#ffffff'); m.material.opacity = k * 0.9 * Math.sin(ph * Math.PI);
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
function camOn(obj, p0, t0, p1, t1, u, fov = 40, shake = 0, ts = 0) {
  obj.updateMatrixWorld(true);
  const w = a => obj.localToWorld(v3(a)).toArray();
  cam(w(p0), w(t0), w(p1), w(t1), u, fov, shake, ts);
}
// standard bear close-up (root local); dy shifts for fat pose
const bearCU = (u, dy = 0, fov = 38) => camOn(C.root, [0, HEADY + 0.2 + dy, 4.1], [0, HEADY - 0.08 + dy, 0.3], [0, HEADY + 0.18 + dy, 3.65], [0, HEADY - 0.06 + dy, 0.3], u, fov);

// ---------- shots ----------
const SHOTS = {
  l01(ts, u) { // wide: Babushka cooks, bear on his cushion watching
    setLighting('day'); bearOnCushion(0.75); mommyAtStove(); breathe(ts);
    M.spoon.visible = true; M.arms[1].rotation.set(-1.0 + Math.sin(ts * 5) * 0.15, 0, 0.25 + Math.cos(ts * 5) * 0.12);
    M.root.rotation.y = Math.PI - 0.25;
    steamPot(ts, 1); blinkBear(ts, [1.6]); bearLook(C, 1.2, 0.6); C.head.rotation.y = 0.25;
    cam([-0.4, 3.3, 8.8], [0.35, 2.75, -1.0], [-0.35, 3.15, 8.0], [0.35, 2.75, -1.0], u, 54);
  },
  l02(ts, u, la, env, shot) { // Babushka close-up: "No touch, Misha."
    setLighting('day'); mommyFacing(); steamPot(ts, 1);
    M.spoon.visible = true; M.arms[1].rotation.set(-1.25, 0, 0.35);
    M.brows[0].rotation.z = -0.25; M.brows[1].rotation.z = 0.25; M.brows.forEach(b => (b.position.y = 0.27));
    mommyMouth(M, mommyTalk(env, la, shot.split) * 0.8, 0);
    bearOnCushion(0.75);
    camOn(M.root, [0, 3.85, 3.9], [0, 4.3, 0], [0, 3.95, 3.3], [0, 4.35, 0], u, 40);
  },
  l03(ts, u) { // over the shoulder (ushanka in foreground) at the pot
    setLighting('day'); bearOnCushion(2.5); breathe(ts); steamPot(ts, 1);
    mommyAtStove(); M.root.position.x = 3.4; M.root.rotation.y = Math.PI + 0.4; M.spoon.visible = true; M.arms[1].rotation.set(-1.0 + Math.sin(ts * 5) * 0.15, 0, 0.25);
    camOn(C.root, [0.7, 2.75, -1.6], [0, 2.9, 4.6], [0.65, 2.7, -1.3], [0, 2.95, 4.6], u, 50);
  },
  l04(ts, u) { // bear front: eyes slide to Babushka
    setLighting('day'); bearOnCushion(0.75); breathe(ts);
    const lk = ramp(ts, 0.3, 0.55); bearLook(C, lerp(0, 1.4, lk), lerp(0, 0.8, lk));
    C.head.rotation.y = lk * 0.18; C.head.rotation.x = -lk * 0.06;
    mommyAtStove(); bearCU(u);
  },
  l05(ts, u) { // "I smile." - big grin + sparkle
    setLighting('day'); bearOnCushion(0.75); breathe(ts, 0.01);
    const g = easeOut(ramp(ts, 0.3, 0.55)); bearMouth(C, 0, g);
    C.head.rotation.y = 0.18; bearLook(C, 1.4, 0.8);
    bearLids(C, 0.38 + g * 0.12);
    const sp = ramp(ts, 0.72, 1.2); C.sparkle.visible = sp > 0 && sp < 1;
    C.sparkle.scale.setScalar(Math.sin(sp * Math.PI) * 0.8 + 0.001); C.sparkle.rotation.z = sp * 1.5;
    bearCU(u, 0, 36);
  },
  l06(ts, u) { // Babushka squints
    setLighting('day'); mommyFacing(); steamPot(ts, 1); M.spoon.visible = true; M.arms[1].rotation.set(-0.3, 0, 0.2);
    const sq = easeOut(ramp(ts, 0.15, 0.5));
    mommyLids(M, sq * 0.55);
    M.brows[0].rotation.z = -0.3 * sq; M.brows[1].rotation.z = 0.15 * sq; M.brows[0].position.y = 0.3 - 0.05 * sq;
    M.pupils.forEach(p => (p.position.x = -0.04 * sq));
    M.head.rotation.z = 0.06 * sq; M.head.rotation.y = -0.1 * sq;
    mommyMouth(M, 0, 0); M.mouth.scale.x = 0.18;
    bearOnCushion(0.75);
    camOn(M.root, [0.15, 4.2, 3.4], [0, 4.4, 0], [0.1, 4.3, 2.75], [0, 4.42, 0], u, 40);
  },
  l07(ts, u) { // Babushka yawns, night scarf on
    setLighting('day'); mommyFacing(); M.hair.visible = false; M.bonnet.visible = true;
    const y = Math.sin(clamp(ramp(ts, 0.1, 1.5)) * Math.PI);
    mommyMouth(M, y * 1.0, 0); mommyLids(M, 0.15 + y * 0.85);
    M.arms[0].rotation.set(-2.4 * y, 0, -0.5 * y); M.arms[1].rotation.set(-0.2 * y, 0, 0.6 * y);
    M.head.rotation.x = -0.15 * y;
    bearOnCushion(0.75);
    camOn(M.root, [0, 4.0, 4.0], [0, 4.2, 0], [0, 4.05, 3.5], [0, 4.25, 0], u, 42);
  },
  l08(ts, u, la, env, shot) { // lights off: bear "asleep", then one eye... both eyes open in the dark
    const off = ts > shot.lineStart - shot.start + shot.lineDur + 0.02;
    setLighting(off ? 'night' : 'day');
    bearOnCushion(0.75); M.root.visible = false;
    bearLids(C, off ? (ts > shot.dur - 0.35 ? 0.2 : 1) : 1); breathe(ts, 0.02);
    cam([-0.9, 2.6, 6.6], [-0.9, 1.6, -0.2], [-0.85, 2.5, 6.0], [-0.9, 1.6, -0.2], u, 50);
  },
  l09(ts, u) { // "Davai. I tiptoe." sneaky tiptoe across the floor (side view)
    setLighting('night'); M.root.visible = false;
    const x = lerp(-0.6, 1.6, u);
    C.root.position.set(x, 0.04, 1.6); C.root.rotation.y = Math.PI / 2;
    const step = ts * 6.5;
    C.legs.forEach((l, i) => { const ph = step + (i ? Math.PI : 0); l.rotation.x = Math.sin(ph) * 0.45; });
    C.root.position.y += Math.abs(Math.sin(step)) * 0.08;
    C.body.rotation.x = 0.12;
    C.arms.forEach((a, i) => a.rotation.set(-1.25 + Math.sin(step + i * Math.PI) * 0.12, 0, (i ? 1 : -1) * 0.25));
    C.head.rotation.y = Math.sin(ts * 3.2) * 0.35;
    bearLook(C, Math.sin(ts * 3.2) > 0 ? 1.3 : -1.3, 0); bearLids(C, 0.2);
    cam([x + 0.2, 2.2, 7.2], [x + 0.3, 1.25, 1.6], [x + 0.5, 2.15, 6.6], [x + 0.4, 1.25, 1.6], u, 42);
  },
  l10(ts, u, la, env, shot) { // on the counter, paw lifts the lid -> golden glow
    setLighting('night'); M.root.visible = false; bearOnCounter(Math.PI / 2);
    const reach = easeOut(ramp(ts, 0.0, 0.3));
    const lift = easeOut(ramp(ts, 0.3, 0.85));
    C.arms[1].rotation.set(-1.15 * reach - 0.5 * lift, 0, 0.35 * reach);
    C.head.rotation.x = 0.35; bearLook(C, 0, -1); bearLids(C, 0.2);
    K.lid.position.set(0.35 * lift, 0.74 + lift * 0.55, -0.75 * lift); K.lid.rotation.x = -lift * 0.7;
    K.glow.material.opacity = 0; potLight.intensity = lift * 7;
    steamPot(ts, lift * 0.45, '#fff3c4');
    K.glow.scale.setScalar(0.6); K.glow.position.y = 1.5;
    cam([3.6, 5.0, -0.9], [1.0, 3.95, -3.1], [3.3, 4.95, -1.3], [1.0, 3.95, -3.1], u, 44);
  },
  l12(ts, u) { // "Bear not need spoon." tosses spoon away, deadpan
    setLighting('night'); M.root.visible = false; bearOnCounter(0.45);
    K.lid.visible = false; potLight.intensity = 4;
    const toss = ramp(ts, 0.85, 1.25);
    C.arms[1].rotation.set(-0.9 - toss * 1.2, 0, 0.3 + toss * 0.3);
    C.root.updateMatrixWorld(true);
    if (toss < 0.15) {
      C.arms[1].updateMatrixWorld(true);
      const p = C.arms[1].localToWorld(v3([0, -0.62, 0.08])); SPOON.position.copy(p);
      SPOON.quaternion.copy(C.arms[1].getWorldQuaternion(new THREE.Quaternion())); SPOON.rotateX(Math.PI);
    } else {
      const f = ts - 0.9;
      SPOON.position.copy(C.root.localToWorld(v3([1.0 + f * 3.0, HEADY - 0.1 + f * 2.5 - f * f * 6, 0.8])));
      SPOON.rotation.set(0, 0, f * 14);
    }
    SPOON.visible = true;
    bearLids(C, 0.45); bearLook(C, 0, 0);
    camOn(C.root, [0, HEADY + 0.15, 4.4], [0, HEADY - 0.2, 0.3], [0, HEADY + 0.12, 3.95], [0, HEADY - 0.18, 0.3], u, 40);
  },
  l13(ts, u) { // lifts the whole pot and drinks it -> belly inflates
    setLighting('night'); M.root.visible = false; bearOnCounter(0.45);
    potLight.intensity = 3;
    const up = easeOut(ramp(ts, 0.0, 0.35));
    const tip = easeOut(ramp(ts, 0.3, 0.6)) * (1 - ramp(ts, 1.45, 1.7));
    const open = easeOut(ramp(ts, 0.3, 0.5)) * (1 - ramp(ts, 1.3, 1.5));
    bearMouth(C, open * 0.9, 0); C.head.rotation.x = -0.45 * open;
    const inflate = easeOut(ramp(ts, 1.4, 2.1));
    const bounce = Math.sin(ramp(ts, 2.1, 2.6) * Math.PI) * 0.1;
    bearFat(inflate + bounce);
    bearLids(C, open > 0.5 ? 0.85 : 0.38 + inflate * 0.2);
    C.arms.forEach((a, i) => a.rotation.set(-2.55 * up * (1 - ramp(ts, 1.5, 1.8)), 0, (i ? -1 : 1) * 0.18 * up));
    C.root.updateMatrixWorld(true);
    const pp = C.root.localToWorld(v3([0, HEADY + 0.25 + 0.35 * up - 0.15 * tip, 0.55 + 0.2 * (1 - up)]));
    K.pot.position.copy(pp); K.pot.scale.setScalar(0.62); K.pot.rotation.set(0, 0, 0); K.pot.rotateY(C.root.rotation.y); K.pot.rotateX(-0.15 * up - 1.6 * tip);
    K.lid.visible = false;
    K.chunks.forEach((c, i) => { c.visible = ts < 0.55 + i * 0.09; });
    if (ts > 1.5) K.pot.visible = false;
    camOn(C.root, [1.5, HEADY + 0.4, 4.3], [0, HEADY - 0.05, 0.3], [1.3, HEADY + 0.35, 3.8], [0, HEADY - 0.05, 0.3], u, 46);
  },
  l14(ts, u) { // back on the cushion, fat, smoking: "Nobody need to know."
    setLighting('night'); M.root.visible = false; bearOnCushion(0.75);
    bearFat(1); breathe(ts, 0.03);
    C.body.rotation.x = -0.12; C.head.rotation.x = -0.1;
    bearLids(C, 0.55); bearLook(C, 0.6, 0.3);
    C.arms[0].rotation.set(-0.25, 0, -0.5); C.arms[1].rotation.set(-0.25, 0, 0.5);
    smoke(ts, 1);
    K.stew.visible = false;
    camOn(C.root, [0.9, HEADY + 0.7, 4.2], [0, HEADY - 0.4, 0.2], [0.75, HEADY + 0.55, 3.6], [0, HEADY - 0.4, 0.2], u, 44);
  },
  l15(ts, u) { // morning: Babushka lifts lid -> empty pot
    setLighting('morning'); M.root.position.set(2.7, 0, -1.3); M.root.rotation.y = Math.PI + 0.45; M.hair.visible = false; M.bonnet.visible = true;
    K.stew.visible = false; K.potInside.visible = true;
    const lift = Math.pow(ramp(ts, 1.15, 1.55), 2);
    K.lid.position.set(0.2 * lift, 0.74 + lift * 4.0, 0.6 * lift); K.lid.rotation.x = lift * 0.5;
    cam([1.45, 6.3, -0.9], [1.7, 2.9, -3.2], [1.5, 6.0, -1.3], [1.7, 2.9, -3.2], u, 40);
  },
  l16(ts, u) { // Babushka deadpan stare
    setLighting('morning'); mommyFacing(); M.hair.visible = false; M.bonnet.visible = true;
    mommyLids(M, 0.35); M.pupils.forEach(p => (p.position.x = -0.045));
    M.brows[0].position.y = 0.26; M.brows[1].position.y = 0.26;
    M.brows[0].rotation.z = 0.12; M.brows[1].rotation.z = -0.12;
    M.mouth.scale.x = 0.16;
    K.stew.visible = false; K.potInside.visible = true;
    camOn(M.root, [0, 4.1, 3.6], [0, 4.35, 0], [0, 4.25, 2.6], [0, 4.4, 0], u, 40);
  },
  l17(ts, u, la, env, shot) { // fat bear, shifty: "Was cat, Babushka."
    setLighting('morning'); bearOnCushion(0.75); M.root.visible = false;
    bearFat(1);
    const talk = mommyTalk(env, la, shot.split);
    bearMouth(C, talk * 0.45, 0);
    bearLook(C, Math.sin(ts * 5) > 0 ? -1.4 : 1.4, 0); C.head.rotation.y = Math.sin(ts * 5) * 0.08 + 0.1;
    bearLids(C, 0.42);
    bearCU(u, 0.14, 40);
  },
  l18(ts, u, la, env) { // Babushka: "We not have cat."
    setLighting('morning'); mommyFacing(); M.hair.visible = false; M.bonnet.visible = true;
    mommyLids(M, 0.3); M.pupils.forEach(p => (p.position.x = -0.045));
    M.brows[0].rotation.z = 0.1; M.brows[1].rotation.z = -0.1; M.brows.forEach(b => (b.position.y = 0.26));
    mommyMouth(M, mommyTalk(env, la) * 0.7, 0);
    camOn(M.root, [-0.1, 4.15, 3.3], [0, 4.38, 0], [-0.1, 4.2, 2.9], [0, 4.4, 0], u, 40);
  },
  l19(ts, u, la, env, shot) { // Babushka smiles + holds up the horseradish jar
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
  l20(ts, u, la, env, shot) { // BLYAT: turns red, eyes pop, ushanka flies off, steam
    setLighting('morning'); bearOnCushion(0.75); M.root.visible = false;
    bearFat(1);
    const heat = easeOut(ramp(ts, 0.0, 0.55));
    setBearHeat(C, heat);
    const pop = easeOut(ramp(ts, 0.45, 0.6));
    C.eyes.forEach(e => e.scale.set(1 + pop * 0.3, 1 + pop * 0.6, 1));
    bearLids(C, 0.38 * (1 - pop)); bearLook(C, 0, 0);
    const shout = la > 0 ? Math.max(0.75, mommyTalk(env, la)) : 0;
    const op = Math.min(1, shout * 0.9 + (la > shot.lineDur ? 0.75 : 0));
    bearMouth(C, op, 0);
    const fly = ramp(la, 0.0, 0.35);
    C.hat.position.y = 0.26 + Math.sin(fly * Math.PI * 0.5) * 0.35 - Math.max(0, la - 0.35) * 0.0;
    C.hat.rotation.z = Math.sin(la * 18) * 0.12 * fly;
    earSteam(ts, heat);
    const sh = ts > shot.lineStart - shot.start - 0.05 ? 0.035 * (1 - ramp(ts, 1.6, 3.0)) : 0;
    camOn(C.root, [0, HEADY + 0.4, 4.3], [0, HEADY + 0.05, 0.3], [0, HEADY + 0.38, 3.75], [0, HEADY + 0.07, 0.3], clamp(u * 2.5), 38, sh, ts);
  },
};

function resetWorld() {
  resetBear(C); resetMommy(M); C.root.visible = true; M.root.visible = true;
  C.body.rotation.set(0, 0, 0); C.hat.position.set(0, 0.26, -0.02); C.hat.rotation.set(0, 0, 0);
  SPOON.visible = false;
  K.pot.visible = true; K.pot.position.set(1.7, 2.73, -3.2); K.pot.rotation.set(0, 0, 0); K.pot.scale.setScalar(1);
  K.lid.visible = true; K.lid.position.set(0, 0.74, 0); K.lid.rotation.set(0, 0, 0);
  K.stew.visible = true; K.potInside.visible = false; K.chunks.forEach(c => (c.visible = true));
  K.glow.material.opacity = 0; K.glow.scale.setScalar(1); K.glow.position.y = 2.25; potLight.intensity = 0;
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

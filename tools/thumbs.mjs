import {createRequire} from 'module';
import fs from 'fs';
const {chromium} = createRequire(process.env.PW || '/opt/node22/lib/node_modules/')('playwright');
process.chdir(new URL('..', import.meta.url).pathname);
const b = await chromium.launch({args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader']});
const html = fs.readFileSync('index.local.html', 'utf8').replace('window.pageReady=true;', 'window.T={slotIs:k=>ACCS.find(x=>x[0]===k)?.[2],THREE,S,THUMBS,TC,SETS,ACCS,TOPS,OUTERS,SOCKS,SHOES,GLOVES,LAYERS,store,loadGlb,fetchDoll,makeDoll,scene,renderer,dolls,riser,floor,accFile};window.pageReady=true;');
const pg = await (await b.newContext({viewport: {width: 700, height: 600}})).newPage();
pg.on('pageerror', e => console.log('ERR', e.message));
const file = r => fs.readFileSync('.' + new URL(r.request().url()).pathname);
await pg.route('**/x.html', r => r.fulfill({contentType: 'text/html', body: html}));
await pg.route('**/node_modules/**', r => r.fulfill({contentType: 'text/javascript', body: file(r)}));
await pg.route('**/models/**', r => { try { r.fulfill({contentType: 'application/octet-stream', body: file(r)}) } catch { r.abort() } });
await pg.goto('http://localhost:1/x.html');
await pg.waitForFunction(() => window.pageReady, null, {timeout: 12000});
const u = await pg.evaluate(async () => {
  const {slotIs, THREE, THUMBS, TC, SETS, ACCS, TOPS, OUTERS, SOCKS, SHOES, GLOVES, LAYERS, store, loadGlb, fetchDoll, makeDoll, scene, renderer, dolls, riser, floor} = T, W = 156, H = 138;
  T.S.step = 'strip'; dolls.forEach(d => d.root.visible = false); riser.visible = floor.visible = false;
  const cv = document.createElement('canvas'); cv.width = TC * W; cv.height = Math.ceil(THUMBS.length / TC) * H; const g = cv.getContext('2d'), cam = new THREE.PerspectiveCamera(14, W / H, .1, 80), bare = {animal: 'bear', top: 'none', outer: 'none', bottom: 'none', acc: [], accC: {}};
  const doll = makeDoll(); scene.add(doll.root); renderer.setPixelRatio(1); renderer.setSize(W * 2, H * 2, false); renderer.setClearColor(0, 0); scene.background = null;
  const plain = async k => { let c = '#fff'; (await loadGlb('clothes/' + k)).traverse(o => { if (o.material?.name === 'MAT_Cloth') c = '#' + o.material.color.getHexString() }); return c };
  for (const [i, k] of THUMBS.entries()) {
    const set = SETS.flatMap(([n, l]) => l.map(x => [n + x[0], x[1]])).find(x => x[0] === k), acc = ACCS.some(x => x[0] === k), slot = TOPS.some(x => x[0] === k) ? 'top' : OUTERS.some(x => x[0] === k) ? 'outer' : SOCKS.some(x => x[0] === k) ? 'sock' : SHOES.some(x => x[0] === k) ? 'shoe' : GLOVES.some(x => x[0] === k) ? 'glove' : 'bottom';
    const d = set ? {...bare, ...set[1], acc: set[1].acc.filter(a => !["head", "ear", "pin", "cheek", "nose"].includes(ACCS.find(x => x[0] === a)[2]))} : acc ? {...bare, acc: [k]} : {...bare, [slot]: k, [LAYERS[slot][0]]: await plain(k)};
    await fetchDoll(d); doll.look(d, 'R'); doll.pose('front', {x: 0, y: 0, z: 0}, 1, 'R'); doll.step(1);
    const patch = /patch$/.test(k), back = ['backpack', 'backbow', 'angelwings'].includes(k) || slotIs(k) === 'tail'; doll.root.rotation.y = back ? 2.7 : 0; const box = new THREE.Box3(), p = new THREE.Vector3(); doll.root.updateMatrixWorld(true); const gear = new Set(doll.gear());
    doll.root.traverse(o => { if (o.isPoints || o.isSprite) { o.visible = false; return } if (!o.isMesh) return; let q = o; while (q && !gear.has(q)) q = q.parent; let shown = true; for (let r = o; r; r = r.parent) if (r !== doll.root && !r.visible && r.isMesh) shown = false; o.visible = !!q && shown; if (o.visible) { const a = o.geometry.attributes.position; for (let j = 0; j < a.count; j += 5) { p.fromBufferAttribute(a, j); if (o.isSkinnedMesh) o.applyBoneTransform(j, p); p.applyMatrix4(o.matrixWorld); if (!patch || p.z > .2 && Math.abs(p.x - .22) < .2) box.expandByPoint(p) } } });
    const yaw = ['cap', 'bag', 'totebag', 'shoulderbag', 'crossbag', 'watch'].includes(k) ? .55 : 0, c = box.getCenter(new THREE.Vector3()), s = box.getSize(new THREE.Vector3()), R = Math.max((s.y + s.z * .2) / 2, (s.x * Math.cos(yaw) + s.z * Math.abs(Math.sin(yaw))) / 2 * H / W) * 1.1, D = R / Math.tan(cam.fov * Math.PI / 360) + s.z / 2;
    cam.position.set(c.x + Math.sin(yaw) * D * .98, c.y + D * .17, c.z + Math.cos(yaw) * D * .98); cam.lookAt(c); cam.updateProjectionMatrix(); renderer.clippingPlanes = patch ? [new THREE.Plane(new THREE.Vector3(0, 0, 1), -.1)] : []; renderer.shadowMap.needsUpdate = true; renderer.render(scene, cam);
    g.drawImage(renderer.domElement, i % TC * W, Math.floor(i / TC) * H, W, H);
  }
  return cv.toDataURL('image/webp', .6);
});
fs.writeFileSync('blender/plush-booth/thumbs.webp', Buffer.from(u.split(',')[1], 'base64'));
await b.close();

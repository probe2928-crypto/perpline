/* Perpline Cup Series — real-time 3D hero (three.js r128, self-hosted).
   <div class="gl" data-mode="single|ring" data-colors="#F0B90B,#..." data-accent="#F0B90B"></div>
   Falls back to the SVG trophy when WebGL is missing or reduced motion is on. */
(function () {
  var RM = matchMedia('(prefers-reduced-motion:reduce)').matches;
  function ok() { try { var c = document.createElement('canvas'); return !!(window.WebGLRenderingContext && (c.getContext('webgl') || c.getContext('experimental-webgl'))); } catch (e) { return false; } }
  function boot() {
    if (RM || !window.THREE || !ok()) return;
    document.querySelectorAll('.gl[data-mode]').forEach(init);
  }
  function coinTex(accent) {
    var c = document.createElement('canvas'); c.width = c.height = 256; var g = c.getContext('2d');
    var gr = g.createRadialGradient(100, 90, 20, 128, 128, 128); gr.addColorStop(0, '#fff6d0'); gr.addColorStop(.45, accent); gr.addColorStop(1, '#3a2a00');
    g.fillStyle = gr; g.beginPath(); g.arc(128, 128, 126, 0, 6.283); g.fill();
    g.strokeStyle = 'rgba(0,0,0,.35)'; g.lineWidth = 8; g.beginPath(); g.arc(128, 128, 104, 0, 6.283); g.stroke();
    g.fillStyle = 'rgba(0,0,0,.45)'; g.font = 'bold 120px Georgia,serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('T', 128, 136);
    g.fillRect(84, 84, 88, 12);
    var t = new THREE.CanvasTexture(c); t.encoding = THREE.sRGBEncoding; return t;
  }
  function glowTex(col) {
    var c = document.createElement('canvas'); c.width = c.height = 256; var g = c.getContext('2d');
    var gr = g.createRadialGradient(128, 128, 0, 128, 128, 128); gr.addColorStop(0, col); gr.addColorStop(1, 'rgba(0,0,0,0)');
    g.fillStyle = gr; g.fillRect(0, 0, 256, 256); return new THREE.CanvasTexture(c);
  }
  function trophy(color) {
    var grp = new THREE.Group();
    var metal = new THREE.MeshPhysicalMaterial({ color: new THREE.Color(color), metalness: 1, roughness: .16, clearcoat: 1, clearcoatRoughness: .08, side: THREE.DoubleSide });
    var dark = new THREE.MeshPhysicalMaterial({ color: 0x15141a, metalness: .6, roughness: .35, clearcoat: .6 });
    // bowl profile: rounded bottom, steep walls, flared lip
    var pts = [new THREE.Vector2(0.001, 0)];
    for (var i = 1; i <= 28; i++) { var t = i / 28; pts.push(new THREE.Vector2(0.12 + 0.72 * (1 - Math.pow(1 - t, 2.4)) + Math.pow(t, 6) * 0.08, t * 1.45)); }
    pts.push(new THREE.Vector2(0.96, 1.48)); pts.push(new THREE.Vector2(0.9, 1.5)); pts.push(new THREE.Vector2(0.86, 1.44));
    var bowl = new THREE.Mesh(new THREE.LatheGeometry(pts, 96), metal); bowl.position.y = 0.92; grp.add(bowl);
    var rim = new THREE.Mesh(new THREE.TorusGeometry(0.93, .04, 16, 96), metal); rim.rotation.x = Math.PI / 2; rim.position.y = 2.42; grp.add(rim);
    [-1, 1].forEach(function (s) {
      var h = new THREE.Mesh(new THREE.TorusGeometry(.36, .065, 20, 48, Math.PI), metal);
      h.rotation.z = s > 0 ? -Math.PI / 2 : Math.PI / 2; h.position.set(s * 0.86, 1.92, 0); grp.add(h);
    });
    var knot = new THREE.Mesh(new THREE.SphereGeometry(.2, 32, 16), metal); knot.position.y = .78; knot.scale.y = .8; grp.add(knot);
    var stem = new THREE.Mesh(new THREE.CylinderGeometry(.11, .22, .62, 32), metal); stem.position.y = .38; grp.add(stem);
    var cap = new THREE.Mesh(new THREE.CylinderGeometry(.62, .7, .12, 64), metal); cap.position.y = .02; grp.add(cap);
    var base = new THREE.Mesh(new THREE.CylinderGeometry(.82, .9, .42, 64), dark); base.position.y = -.25; grp.add(base);
    var band = new THREE.Mesh(new THREE.CylinderGeometry(.835, .835, .06, 64), metal); band.position.y = -.25; grp.add(band);
    var star = new THREE.Shape(); for (var k = 0; k < 10; k++) { var r = k % 2 ? .13 : .3, a = k / 10 * Math.PI * 2 - Math.PI / 2; k ? star.lineTo(Math.cos(a) * r, -Math.sin(a) * r) : star.moveTo(Math.cos(a) * r, -Math.sin(a) * r); }
    var sm = new THREE.Mesh(new THREE.ExtrudeGeometry(star, { depth: .06, bevelEnabled: true, bevelSize: .015, bevelThickness: .015, bevelSegments: 2 }), metal);
    sm.position.set(0, 1.86, .8); grp.add(sm);
    grp.position.y = -1.05;
    return grp;
  }
  function init(el) {
    var mode = el.dataset.mode, colors = (el.dataset.colors || el.dataset.accent || '#F0B90B').split(','), accent = el.dataset.accent || colors[0];
    var W = el.clientWidth || 400, H = el.clientHeight || 400;
    var renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' });
    renderer.setPixelRatio(Math.min(2, window.devicePixelRatio || 1)); renderer.setSize(W, H);
    renderer.setClearColor(0x000000, 0); renderer.outputEncoding = THREE.sRGBEncoding; renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.15;
    el.appendChild(renderer.domElement);
    var scene = new THREE.Scene();
    var pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(new THREE.RoomEnvironment(), .04).texture;
    var cam = new THREE.PerspectiveCamera(32, W / H, .1, 100); cam.position.set(0, .6, mode === 'ring' ? 12.5 : 8.6);
    var key = new THREE.SpotLight(new THREE.Color(accent), 6, 30, .5, .6); key.position.set(-4, 6, 4); scene.add(key);
    var rim = new THREE.PointLight(0xffffff, 2.2, 20); rim.position.set(4, 2, -3); scene.add(rim);
    scene.add(new THREE.AmbientLight(0xffffff, .25));
    var world = new THREE.Group(); scene.add(world);
    var trophies = [];
    if (mode === 'ring') {
      colors.forEach(function (c, i) {
        var t = trophy(c); t.scale.setScalar(.56); var a = i / colors.length * Math.PI * 2;
        t.userData.a = a; t.position.set(Math.sin(a) * 2.45, -1.05 * .56, Math.cos(a) * 2.45); world.add(t); trophies.push(t);
      });
    } else { var t0 = trophy(colors[0]); world.add(t0); trophies.push(t0); }
    // glow disc
    var glow = new THREE.Mesh(new THREE.PlaneGeometry(4.6, 4.6), new THREE.MeshBasicMaterial({ map: glowTex(accent), transparent: true, opacity: .55, blending: THREE.AdditiveBlending, depthWrite: false }));
    glow.rotation.x = -Math.PI / 2; glow.position.y = -1.5; scene.add(glow);
    // coins
    var coinMat = new THREE.MeshPhysicalMaterial({ map: coinTex(accent), metalness: .9, roughness: .25, clearcoat: 1 });
    var edgeMat = new THREE.MeshPhysicalMaterial({ color: new THREE.Color(accent), metalness: 1, roughness: .3 });
    var coinGeo = new THREE.CylinderGeometry(.24, .24, .045, 48);
    var coins = [];
    for (var i = 0; i < (mode === 'ring' ? 22 : 16); i++) {
      var m = new THREE.Mesh(coinGeo, [edgeMat, coinMat, coinMat]);
      m.userData = { r: (mode === 'ring' ? 3.4 : 1.6) + Math.random() * (mode === 'ring' ? 1.4 : 1.1), a: Math.random() * 6.28, s: (.15 + Math.random() * .25) * (Math.random() < .5 ? 1 : -1), y: -1 + Math.random() * 3.2, spin: .6 + Math.random() * 1.6, ph: Math.random() * 6.28 };
      m.scale.setScalar(.6 + Math.random() * .7); scene.add(m); coins.push(m);
    }
    // sparkles
    var N = 260, pos = new Float32Array(N * 3), spd = [];
    for (var j = 0; j < N; j++) { pos[j * 3] = (Math.random() - .5) * 10; pos[j * 3 + 1] = (Math.random() - .5) * 7; pos[j * 3 + 2] = (Math.random() - .5) * 6; spd.push(.004 + Math.random() * .01); }
    var pg = new THREE.BufferGeometry(); pg.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    var sp = new THREE.Points(pg, new THREE.PointsMaterial({ color: new THREE.Color(accent), size: .045, transparent: true, opacity: .8, blending: THREE.AdditiveBlending, depthWrite: false }));
    scene.add(sp);
    var mx = 0, my = 0, tx = 0, ty = 0, vis = true, t = 0, last = performance.now();
    addEventListener('mousemove', function (e) { tx = e.clientX / innerWidth - .5; ty = e.clientY / innerHeight - .5; }, { passive: true });
    new IntersectionObserver(function (es) { vis = es[0].isIntersecting; }).observe(el);
    function rs() { W = el.clientWidth; H = el.clientHeight; if (!W || !H) return; renderer.setSize(W, H); cam.aspect = W / H; cam.updateProjectionMatrix(); }
    addEventListener('resize', rs);
    function frame(now) {
      requestAnimationFrame(frame);
      if (!vis || document.hidden) { last = now; return; }
      var dt = Math.min(.05, (now - last) / 1000); last = now; t += dt;
      mx += (tx - mx) * .05; my += (ty - my) * .05;
      if (mode === 'ring') {
        world.rotation.y = t * .25;
        trophies.forEach(function (tr) { tr.rotation.y = -world.rotation.y + Math.sin(t + tr.userData.a) * .3; tr.position.y = -.65 + Math.sin(t * 1.3 + tr.userData.a) * .12; });
      } else {
        var tr = trophies[0]; tr.rotation.y = Math.sin(t * .5) * .65 + t * .15; tr.position.y = -1.05 + Math.sin(t * 1.2) * .09;
      }
      coins.forEach(function (c) { var u = c.userData; u.a += u.s * dt; c.position.set(Math.cos(u.a) * u.r, u.y + Math.sin(t * .8 + u.ph) * .25, Math.sin(u.a) * u.r); c.rotation.x = Math.PI / 2 + Math.sin(t * u.spin + u.ph) * .6; c.rotation.z += u.spin * dt; });
      var p = pg.attributes.position.array; for (var k = 0; k < N; k++) { p[k * 3 + 1] += spd[k]; if (p[k * 3 + 1] > 3.5) p[k * 3 + 1] = -3.5; } pg.attributes.position.needsUpdate = true;
      key.intensity = 5 + Math.sin(t * 1.4) * 1.2;
      cam.position.x = mx * 1.4; cam.position.y = .6 - my * .9; cam.lookAt(0, mode === 'ring' ? -.1 : .3, 0);
      renderer.render(scene, cam);
    }
    requestAnimationFrame(frame);
    el.closest('.cstage') && el.closest('.cstage').classList.add('gl-on');
  }
  if (document.readyState === 'complete') boot(); else addEventListener('load', boot);
})();

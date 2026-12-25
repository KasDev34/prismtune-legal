// Scène 3D légère (WebGL2, sans bibliothèque) : chaque note du morceau soulève son anneau.
export function cristal(cv) {
  const gl = cv.getContext('webgl2', { antialias: true, alpha: false }); if (!gl) return null;
  const sh = (t, s) => { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) throw gl.getShaderInfoLog(o); return o; };
  const prog = (v, f) => { const p = gl.createProgram(); gl.attachShader(p, sh(gl.VERTEX_SHADER, v)); gl.attachShader(p, sh(gl.FRAGMENT_SHADER, f)); gl.linkProgram(p); return p; };
  const COM = `#version 300 es
  precision highp float; uniform float T,A,Z; uniform vec2 C; 
  vec4 cam(vec3 p){ float a=T*.06; p.xz=mat2(cos(a),-sin(a),sin(a),cos(a))*p.xz; float b=.47; p.y-=1.2; p.yz=mat2(cos(b),sin(b),-sin(b),cos(b))*p.yz; p.z-=Z; return vec4(p.x*2.1/A+C.x*-p.z,p.y*2.1+C.y*-p.z,-p.z-1.,-p.z);} `;
  const cubes = prog(COM + `
  layout(location=0) in vec3 P; layout(location=1) in vec3 N; layout(location=2) in vec4 I; uniform float E[16]; out vec3 n,q; out float r,e;
  void main(){ float k=I.z; int i=int(k); e=mix(E[i],E[min(i+1,15)],fract(k)); r=I.z/15.; float h=.10+e*1.75*(1.-r*.45); vec3 p=P*vec3(.105,1.,.105); p.y=(P.y*.5+.5)*h; float c=cos(I.w),s=sin(I.w); p.xz=mat2(c,s,-s,c)*p.xz; n=N; n.xz=mat2(c,s,-s,c)*N.xz; p.xz+=I.xy; q=vec3(p.xz,P.y*.5+.5); gl_Position=cam(p);} `, `#version 300 es
  precision highp float; in vec3 n,q; in float r,e; out vec4 o; vec3 arc(float t){ return .55+.45*cos(6.283*(t+vec3(0.,.36,.67))); }
  void main(){ vec3 c=mix(vec3(1.,.72,.38),vec3(1.,.36,.27),smoothstep(.0,.42,r)); c=mix(c,vec3(.86,.16,.42),smoothstep(.36,.68,r)); c=mix(c,vec3(.54,.29,.69),smoothstep(.62,1.,r)); c=mix(c,arc(r*1.6+.05),.08);
  float l=.22+.78*max(0.,dot(normalize(n),normalize(vec3(-.35,.9,.45)))); float d=1./(1.+dot(q.xy,q.xy)*.16); float top=step(.5,n.y); vec3 k=c*(l*(.16+1.5*d)+e*(.35+.9*q.z))+vec3(1.,.93,.85)*top*(.10*d+e*.5); k*=1.-.8*smoothstep(.72,1.,r)*(1.-e); o=vec4(max(vec3(.051,.035,.031),pow(k*.95,vec3(.86))),1.);} `);
  const verre = prog(COM + `layout(location=0) in vec3 P; layout(location=1) in vec3 N; uniform float K; out vec3 n; out float y; void main(){ float a=T*.35; mat2 m=mat2(cos(a),-sin(a),sin(a),cos(a)); vec3 p=P*1.35; p.xz=m*p.xz; n=N; n.xz=m*N.xz; y=P.y; p.y+=1.55+K*.10; gl_Position=cam(p);} `, `#version 300 es
  precision highp float; in vec3 n; in float y; uniform float K; out vec4 o; void main(){ vec3 m=normalize(n); float f=pow(1.-abs(m.z),1.6); vec3 a=.5+.5*cos(6.283*(m.x*.55+m.y*.3+vec3(.02,.12,.28))); vec3 c=mix(vec3(.16,.10,.09),a*vec3(1.,.82,.74),.55+f*.45); c+=pow(max(0.,dot(m,normalize(vec3(-.4,.55,.74)))),9.)*vec3(1.,.95,.88)*1.25; c+=K*.25*vec3(1.,.8,.6)*(1.-y); o=vec4(c,1.);} `);
  const rai = prog(COM + `layout(location=0) in vec3 P; uniform float K; out vec2 u; void main(){ u=P.xy; vec4 a=cam(vec3(0.,P.y*4.2+2.95,0.)); a.x+=P.x*.05*a.w/A; gl_Position=a;} `, `#version 300 es
  precision highp float; in vec2 u; uniform float K; out vec4 o; void main(){ float d=abs(u.x); float c=exp(-d*d*90.)+.16*exp(-d*d*7.); o=vec4(vec3(1.,.93,.84)*c*(.75+K*.5)*pow(1.-u.y,1.4),1.);} `);
  const tab = (tri) => { const v = []; for (const [a, b, c] of tri) { const u = b.map((x, i) => x - a[i]), w = c.map((x, i) => x - a[i]); const n = [u[1]*w[2]-u[2]*w[1], u[2]*w[0]-u[0]*w[2], u[0]*w[1]-u[1]*w[0]], l = Math.hypot(...n); for (const p of [a, b, c]) v.push(...p, ...n.map(x => x / l)); } return new Float32Array(v); };
  const cube = []; const f = (o, u, v) => { const p = (a, b) => o.map((x, i) => x + u[i] * a + v[i] * b); cube.push([p(-1,-1), p(1,-1), p(1,1)], [p(-1,-1), p(1,1), p(-1,1)]); };
  f([0,1,0],[0,0,1],[1,0,0]); f([1,0,0],[0,1,0],[0,0,1]); f([-1,0,0],[0,0,1],[0,1,0]); f([0,0,1],[1,0,0],[0,1,0]); f([0,0,-1],[0,1,0],[1,0,0]);
  const S = 6, g = [], R = (r, y, k) => [Math.cos(k / S * 6.2832) * r, y, Math.sin(k / S * 6.2832) * r];
  for (let k = 0; k < S; k++) { g.push([[0,0,0], R(.62,.86,k), R(.62,.86,k+1)], [R(.62,.86,k), R(.46,1.06,k+.5), R(.62,.86,k+1)], [R(.62,.86,k), R(.46,1.06,k-.5), R(.46,1.06,k+.5)], [[0,1.06,0], R(.46,1.06,k+.5), R(.46,1.06,k-.5)]); }
  const inst = []; for (let r = 0; r < 16; r++) { const ray = .34 + r * .315, m = Math.round(ray * 20.5); for (let i = 0; i < m; i++) { const a = i / m * 6.2832 + r * .13; inst.push(Math.cos(a) * ray, Math.sin(a) * ray, Math.min(15, r), a); } }
  const vao = (data, stride) => { const a = gl.createVertexArray(); gl.bindVertexArray(a); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, data, gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, stride, 0); if (stride > 12) { gl.enableVertexAttribArray(1); gl.vertexAttribPointer(1, 3, gl.FLOAT, false, stride, 12); } return a; };
  const cd = tab(cube), gd = tab(g), va = vao(cd, 24); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(inst), gl.STATIC_DRAW); gl.enableVertexAttribArray(2); gl.vertexAttribPointer(2, 4, gl.FLOAT, false, 0, 0); gl.vertexAttribDivisor(2, 1);
  const vg = vao(gd, 24), vr = vao(new Float32Array([-1,0,0, 1,0,0, -1,1,0, 1,1,0]), 12), E = new Float32Array(16); let K = 0, T = 3;
  const o = { cx: 0, cy: 0, z: 8.6, frappe(n, v) { const i = Math.max(0, Math.min(15, Math.round((n - 50) / 2.05))); E[i] = Math.min(1, E[i] + .85); if (i) E[i - 1] = Math.min(1, E[i - 1] + .32); if (i < 15) E[i + 1] = Math.min(1, E[i + 1] + .32); if (v === 0) K = 1; },
    dessine(dt) { const d = Math.min(2, devicePixelRatio), w = cv.clientWidth * d | 0, h = cv.clientHeight * d | 0; if (!w) return; if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; } T += dt; for (let i = 0; i < 16; i++) E[i] *= Math.exp(-dt * 2.6); K *= Math.exp(-dt * 3);
      gl.viewport(0, 0, w, h); gl.clearColor(.051, .035, .031, 1); gl.clear(16640); gl.enable(gl.DEPTH_TEST);
      const u = (p, n) => gl.getUniformLocation(p, n), com = p => { gl.useProgram(p); gl.uniform1f(u(p, 'T'), T); gl.uniform1f(u(p, 'A'), w / h); gl.uniform1f(u(p, 'Z'), o.z); gl.uniform2f(u(p, 'C'), o.cx, o.cy); gl.uniform1f(u(p, 'K'), K); };
      com(cubes); gl.uniform1fv(u(cubes, 'E'), E); gl.bindVertexArray(va); gl.drawArraysInstanced(gl.TRIANGLES, 0, cd.length / 6, inst.length / 4);
      com(verre); gl.bindVertexArray(vg); gl.drawArrays(gl.TRIANGLES, 0, gd.length / 6);
      com(rai); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE); gl.depthMask(false); gl.bindVertexArray(vr); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); gl.depthMask(true); gl.disable(gl.BLEND); } };
  // où tombe la pointe du cristal dans la page (même calcul que la caméra ci-dessus)
  o.pointe = () => { const b = .47, y = .35 + K * .1, w = o.z - Math.sin(b) * y, Y = Math.cos(b) * y; return { x: (o.cx * .5 + .5) * cv.clientWidth, y: (.5 - (Y * 2.1 / w + o.cy) * .5) * cv.clientHeight }; };
  return o;
}

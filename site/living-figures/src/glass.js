// Tablets of clear glass. Each picture point follows its own ray into the tablet: the ray bends at the surface, is thrown back inside by the walls or leaves through them, and meets the stone or the lamps. The carving is ground into the marked face and is matt.
import * as T from "three"; import { at, tex } from "./stage.js"; import { SHAPE, TH, ROUND } from "./shape.js"; import { spot } from "./tablet.js"; import { LAMP } from "./lamp.glsl.js"; import { mirror } from "./mirror.js";
const V3 = (x, y, z) => new T.Vector3(x, y, z);
/* one closed body: two faces and the rounded wall */
function body(s, nu = 14, nv = 34) {
  const P = [], I = [], round = d => d >= ROUND ? 0 : ROUND - Math.sqrt(Math.max(0, ROUND * ROUND - (ROUND - d) ** 2)), e = (i, n) => { const t = i / n * 2 - 1, k = Math.sign(t) * (1 - (1 - Math.abs(t)) ** 2.6); return (k + 1) / 2; };
  for (const up of [1, -1]) { const o = P.length / 3; for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) { const [x, y, d] = spot(s, e(i, nu) * 2 - 1, e(j, nv)); P.push(x, y, up * (TH / 2 - round(d))); if (i < nu && j < nv) { const a = o + j * (nu + 1) + i, b = a + 1, c = a + nu + 1, f = c + 1; up > 0 ? I.push(a, b, c, b, f, c) : I.push(a, c, b, b, c, f); } } }
  const rim = []; for (let i = 0; i < nu; i++) rim.push([i, 0]); for (let j = 0; j < nv; j++) rim.push([nu, j]); for (let i = nu; i > 0; i--) rim.push([i, nv]); for (let j = nv; j > 0; j--) rim.push([0, j]);
  const id = ([i, j]) => j * (nu + 1) + i, lo = (nu + 1) * (nv + 1); rim.forEach((r, k) => { const n = rim[(k + 1) % rim.length], a = id(r), b = id(n), c = a + lo, d = b + lo; I.push(a, c, b, b, c, d); });
  const g = new T.BufferGeometry(); g.setAttribute("position", new T.Float32BufferAttribute(P, 3)); g.setIndex(I); g.computeVertexNormals(); return g;
}
const cut = (file, n, k, colour) => { const t = new T.Texture(); t.anisotropy = 8; if (colour) t.colorSpace = T.SRGBColorSpace; t.ready = new Promise(ok => { const m = new Image(); m.crossOrigin = "anonymous"; m.onload = () => { const c = document.createElement("canvas"); c.width = m.width / n; c.height = m.height; c.getContext("2d").drawImage(m, k * c.width, 0, c.width, c.height, 0, 0, c.width, c.height); t.image = c; t.needsUpdate = true; ok(); }; m.onerror = () => ok(); m.src = at(file); }); return t; };
const VERT = `
attribute vec2 aGlass; varying float vK; varying vec3 vL,vN,vC,vW; varying vec2 vG; varying mat3 vR; uniform float uMir;
void main(){ mat3 R=mat3(instanceMatrix); float k=length(R[0]); R/=k; vec4 w=instanceMatrix*vec4(position,1.); vL=position; vN=normal; vR=R; vW=w.xyz; vC=(cameraPosition-instanceMatrix[3].xyz)*R/k; vK=k; vG=aGlass; w.y*=uMir; gl_Position=vG.x<.002?vec4(2.,2.,2.,1.):projectionMatrix*viewMatrix*w; }`;
const FRAG = `
varying float vK; varying vec3 vL,vN,vC,vW; varying vec2 vG; varying mat3 vR; uniform vec3 uWall; uniform sampler2D uNor,uRel,uStone; uniform vec3 uBox; uniform float uSkew; uniform vec2 uSlab;
${LAMP}
const float IOR=1.5;
float fres(float c){ c=abs(c); float g=IOR*IOR-1.+c*c; g=sqrt(g); float a=(g-c)/(g+c), b=(c*(g+c)-1.)/(c*(g-c)+1.); return clamp(.5*a*a*(1.+b*b),0.,1.); }
vec2 uvOf(vec2 p){ return vec2(.5+p.x/4.8,.5+p.y/13.2); }
/* how deeply the carving is ground at a point of the marked face, 0 to 1 */
float ground(vec2 p){ float h=texture2D(uRel,uvOf(p)).r; return smoothstep(.555,.40,h); }
vec3 stone(vec2 p){ vec3 g=texture2D(uStone,p/13.).rgb; return mix(vec3(.066,.069,.073),g,.72)*.86; }
/* what a ray meets once it has left the glass at the point p of the room */
vec3 room(vec3 p,vec3 d){ if(uWall.y>0.&&d.z<-.02){ vec2 q=p.xy+d.xy*((uWall.x-p.z)/d.z); if(q.y>0.&&q.y<uWall.y&&abs(q.x)<uSlab.x) return stone(q)*.55; } if(d.y<-.02){ vec2 q=p.xz+d.xz*(max(p.y,.0)/-d.y); if(abs(q.x)<uSlab.x&&abs(q.y)<uSlab.y) return stone(q); return vec3(.9,.93,.95); } return lab(p,d); }
void main(){
  vec3 d=normalize(vL-vC), N=normalize(vN); float face=smoothstep(.93,.985,N.z), g0=0.;
  if(face>0.){ vec3 t=texture2D(uNor,uvOf(vL.xy)).xyz*2.-1.; g0=ground(vL.xy)*face; N=normalize(mix(N,normalize(vec3(t.xy*.9,t.z)),face)); }
  float c=-dot(d,N); if(c<.02){ N=normalize(N+d*(.02-c)*-1.02); c=max(.02,-dot(d,N)); }
  vec3 T0=vW-vR*vL*vK; float F=fres(c); vec3 seen=F*room(vW,vR*reflect(d,N));
  /* the matt ground of the carving scatters the light of the room */
  vec3 nW=vR*N; float lit=.62+.38*nW.y; float hand=uHandOn*exp(-dot(uHand.xz-vW.xz,uHand.xz-vW.xz)/420.); vec3 EDGE=vec3(.70,.86,1.)*(.92+1.1*hand), milk=EDGE*lit;
  /* light led in from below runs inside the glass, held by total reflection; it comes out where the surface is ground or turns away */
  float rim=1.-abs(normalize(vN).z), turnOut=smoothstep(.02,.45,rim)*(1.-smoothstep(.62,1.,rim)*.80);
  seen+=EDGE*turnOut*.85; vec3 q=vL, r=refract(d,N,1./IOR), thr=vec3(1.-F), acc=vec3(0.); acc+=thr*g0*.86*milk; thr*=1.-g0*.80;
  for(int i=0;i<4;i++){
    float hw=uBox.x-uSkew*q.y/uBox.y; vec3 b=vec3(hw,uBox.y,uBox.z); q=clamp(q,-b*.9999,b*.9999);
    vec3 s=vec3(r.x<0.?-1.:1.,r.y<0.?-1.:1.,r.z<0.?-1.:1.), k=(b*s-q)/(abs(r)+1e-5)*1.; k=abs(k); float t=min(k.x,min(k.y,k.z)); vec3 n=t==k.z?vec3(0.,0.,s.z):t==k.x?vec3(s.x,0.,0.):vec3(0.,s.y,0.);
    q+=r*t; thr*=exp(-t*vec3(.050,.022,.016)); vec3 pw=T0+vR*q*vK;
    if(n.z>.5){ float g=ground(q.xy); acc+=thr*g*EDGE*.20; thr*=1.-g*.6; }
    float cs=dot(r,n), si=IOR*IOR*(1.-cs*cs); if(si<1.){ float f=fres(sqrt(1.-si)); vec3 o=refract(r,-n,IOR); acc+=thr*(1.-f)*room(pw,vR*o); thr*=f; } r=reflect(r,n); if(max(thr.r,thr.b)<.02) break; }
  acc+=thr*vec3(.10,.115,.125);
  gl_FragColor=vec4(acc*vG.x+seen*sqrt(vG.x)*mix(1.,.8,vG.x),vG.x);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`;
/* a set of glass tablets, sixteen of each kind; put(kind, k, matrix), and density(k, optical depth) */
export function makeGlass(scene, light, slab, count = 16, wall = null) {
  const maps = SHAPE.map((_, i) => ({ n: cut("lo/n.webp", 8, i * 2), h: cut("lo/h.webp", 4, i) })), stone = light.stone;
  const meshes = SHAPE.map((s, i) => { const g = body(s), a = new T.InstancedBufferAttribute(new Float32Array(count * 2), 2); a.setUsage(T.DynamicDrawUsage); g.setAttribute("aGlass", a);
    const m = new T.InstancedMesh(g, new T.ShaderMaterial({ vertexShader: VERT, fragmentShader: FRAG, transparent: true, depthWrite: true, blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.OneMinusSrcAlphaFactor, blendSrcAlpha: T.OneFactor, blendDstAlpha: T.OneMinusSrcAlphaFactor, side: T.FrontSide, uniforms: { ...light.u, uNor: { value: maps[i].n }, uRel: { value: maps[i].h }, uStone: { value: stone }, uBox: { value: V3((s.a + s.b) / 2 - .02, s.L / 2 - .1, TH / 2) }, uSkew: { value: (s.b - s.a) / 2 }, uSlab: { value: slab }, uMir: mirror, uWall: { value: wall || V3(0, 0, 0) } } }), count); m.frustumCulled = false; m.renderOrder = 3; m.instanceMatrix.setUsage(T.DynamicDrawUsage); scene.add(m); return m; });
  return { meshes, ready: Promise.all(maps.flatMap(m => [m.n.ready, m.h.ready])), put(i, k, mat) { meshes[i].setMatrixAt(k, mat); meshes[i].instanceMatrix.needsUpdate = true; }, density(k, a, glow = 0) { for (const m of meshes) { m.geometry.attributes.aGlass.setXY(k, a, glow); m.geometry.attributes.aGlass.needsUpdate = true; } }, dispose() { meshes.forEach(m => { m.geometry.dispose(); m.material.dispose(); m.removeFromParent(); m.dispose(); }); maps.forEach(m => { m.n.dispose(); m.h.dispose(); }); } };
}

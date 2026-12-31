// A slab of dark granite with sixteen places. Each place carries the name of its fall, its four bits, and a groove 16 cm long whose light is the probability: one centimetre is one sixteenth. The underside carries the numbers and their sources.
import * as T from "three"; import { tex } from "./stage.js"; import { LAMP } from "./lamp.glsl.js";
const FONT = "'STIX Two Text','Times New Roman',serif";
export const HIDES = `float hides(vec3 pos, vec3 nor, mat4 M, vec3 rad){ vec3 p=(M*vec4(pos,1.)).xyz, n=mat3(M)*nor; if(all(lessThan(abs(p),rad))) return 1.; vec3 f=rad*vec3(p.x<0.?-1.:1.,p.y<0.?-1.:1.,p.z<0.?-1.:1.), s=vec3(rad.x>abs(p.x)?1.:-1.,rad.y>abs(p.y)?1.:-1.,rad.z>abs(p.z)?1.:-1.);
  vec3 a=normalize(vec3(1.,1.,-1.)*f-p),b=normalize(vec3(1.,s.x,s.x)*f-p),c=normalize(vec3(1.,-1.,1.)*f-p),d=normalize(vec3(s.z,s.z,1.)*f-p),e=normalize(vec3(-1.,1.,1.)*f-p),g=normalize(vec3(s.y,1.,s.y)*f-p);
  #define ED(u,v) dot(n,normalize(cross(u,v)+1e-6)*acos(clamp(dot(u,v),-1.,1.)))
  return abs(ED(a,b)+ED(b,c)+ED(c,d)+ED(d,e)+ED(e,g)+ED(g,a))/6.28318; }`;
export const lights = () => { const stone = tex("lo/granite.webp", 1, 1); return { stone, u: { uHand: { value: new T.Vector3(0, 30, 0) }, uHandOn: { value: 0 } } }; };
/* o: { half: [x, z], deep, pitch: [x, z], shift, halves: half width and length of the four tablets, names: [[left, right] x 16], back(g, W, H) } */
export function makeSlab(scene, light, o) {
  const [HX, HZ] = o.half, ink = (w, h) => { const c = document.createElement("canvas"); c.width = w; c.height = h; const t = new T.CanvasTexture(c); t.anisotropy = 8; t.colorSpace = T.NoColorSpace; return [c.getContext("2d"), t]; };
  const small = Math.min(innerWidth, innerHeight) < 600, px = small ? 26 : 44, cw = Math.round(17 * px), ch = Math.round(3 * px), [g, names] = ink(cw * 4, ch * 4);
  const write = () => { g.clearRect(0, 0, cw * 4, ch * 4); g.fillStyle = "#fff"; g.textBaseline = "alphabetic"; o.names.forEach(([a, b], k) => { const x = (k & 3) * cw + .5 * px, y = (k >> 2) * ch + 2.05 * px; g.textAlign = "left"; g.font = `500 ${1.95 * px}px ${FONT}`; g.fillText(a, x, y); g.textAlign = "right"; g.font = `400 ${1.75 * px}px ${FONT}`; g.fillText(b, x + 16 * px, y); }); names.needsUpdate = true; }; write();
  const [gb, under] = ink(small ? 1024 : 2048, Math.round((small ? 1024 : 2048) * HZ / HX)); const writeBack = () => { const c = gb.canvas; gb.clearRect(0, 0, c.width, c.height); gb.fillStyle = "#fff"; o.back(gb, c.width, c.height, FONT); under.needsUpdate = true; }; writeBack();
  document.fonts?.ready.then(() => { write(); writeBack(); light.wake?.(); }); Promise.all([document.fonts?.load?.(`500 20px ${FONT}`), document.fonts?.load?.(`italic 400 20px ${FONT}`)]).then(() => { write(); writeBack(); light.wake?.(); }, () => { });
  const u = { ...light.u, uStone: { value: light.stone }, uNames: { value: names }, uUnder: { value: under }, uP: { value: new Float32Array(16) }, uA: { value: new Float32Array(16) }, uAt: { value: Array.from({ length: 64 }, () => new T.Vector4()) }, uHalf: { value: o.halves.map(h => new T.Vector2(...h)) }, uBox: { value: [0, 1, 2, 3].map(() => new T.Matrix4()) }, uRad: { value: o.halves.map(h => new T.Vector3(h[0], h[1], .9)) }, uOn: { value: 0 }, uOver: { value: -1 } };
  const m = new T.ShaderMaterial({ uniforms: u, vertexShader: `varying vec3 vW,vN; void main(){ vec4 w=modelMatrix*vec4(position,1.); vW=w.xyz; vN=normal; gl_Position=projectionMatrix*viewMatrix*w; }`, fragmentShader: `
varying vec3 vW,vN; uniform sampler2D uStone,uNames,uUnder; uniform float uOver; uniform float uP[16],uA[16],uOn; uniform vec4 uAt[64]; uniform vec2 uHalf[4]; uniform mat4 uBox[4]; uniform vec3 uRad[4];
${LAMP}${HIDES}
const vec2 PITCH=vec2(${o.pitch.map(v => v.toFixed(3)).join()}); const vec2 HALF=vec2(${HX.toFixed(3)},${HZ.toFixed(3)}); const float SHIFT=${o.shift.toFixed(3)};
float box(vec2 p,vec2 b){ vec2 q=abs(p)-b; return length(max(q,0.))+min(max(q.x,q.y),0.); }
void main(){
  vec3 N=normalize(vN), V=normalize(cameraPosition-vW); vec2 st=abs(N.y)>.5?vW.xz:abs(N.x)>.5?vW.zy:vW.xy; vec3 a=texture2D(uStone,st/13.).rgb; a=mix(vec3(.066,.069,.073),a,.72)*1.0;
  float top=step(.5,N.y), bot=step(.5,-N.y), hand=uHandOn*exp(-dot(vW.xz-uHand.xz,vW.xz-uHand.xz)/520.)*top; vec3 light=vec3(.92,.96,1.)*(top*.86+bot*.7+(1.-top-bot)*(.42+.2*N.z)+hand*.9); vec3 col=a*light; float occ=0., cut=0.; vec3 glow=vec3(0.);
  if(top>.5){
    vec2 c=clamp(floor(vW.xz/PITCH)+2.,0.,3.); int k=int(c.y*4.+c.x+.5); vec2 q=vW.xz-(c-1.5)*PITCH; float A=uA[k], P=uP[k];
    for(int i=0;i<4;i++){ vec4 t=uAt[k*4+i]; vec2 e=vW.xz-t.xy; float cs=cos(t.z), sn=sin(t.z); e=vec2(cs*e.x-sn*e.y,sn*e.x+cs*e.y); float d=box(e,uHalf[i]-.2)-.2, w=.22+t.w*.75; occ+=A*(1.-uOn*step(.5,P))*.62*(1.-smoothstep(-w,w*1.5,d)); glow+=A*(1.-uOn*step(.5,P))*vec3(.12,.16,.20)*exp(-pow(max(d,0.)/(.16+t.w*.12),2.))*step(0.,d)*1.; }
    if(uOn>0.) for(int i=0;i<4;i++) occ+=uOn*hides(vW+vec3(0.,.003,0.),vec3(0.,1.,0.),uBox[i],uRad[i]);
    occ=clamp(occ,0.,.94);
    /* the groove and its light */
    vec2 r=q-vec2(0.,SHIFT); float gv=box(r-vec2(0.,5.7),vec2(8.,.13)), aa=.7*length(vec2(dFdx(vW.x),dFdy(vW.x))); float in0=1.-smoothstep(-aa,aa,gv); float fill=in0*(1.-smoothstep(-aa,aa,r.x+8.-16.*P));
    col*=1.-.72*in0; glow+=fill*vec3(.20,.32,1.35)*1.15+vec3(.05,.08,.42)*exp(-pow(length(vec2(max(0.,max(-8.-r.x,r.x+8.-16.*P)),r.y-5.7))/.75,2.))*smoothstep(0.,.02,P)*.55;
    vec2 n=vec2((r.x+8.5)/17.,(r.y-6.45)/3.); if(n.x>0.&&n.x<1.&&n.y>0.&&n.y<1.) cut=texture2D(uNames,vec2((c.x+n.x)/4.,1.-(c.y+n.y)/4.)).a*max(mix(.66,.95,smoothstep(0.,.55,P)),abs(float(k)-uOver)<.5?1.:0.);
  }
  if(bot>.5) cut=texture2D(uUnder,vec2(.5+vW.x/HALF.x*.5,.5+vW.z/HALF.y*.5)).a*.86;
  col=mix(col,vec3(.70,.74,.77)*(.8+.5*hand),cut);
  float edge=min(HALF.x-abs(vW.x),HALF.y-abs(vW.z)); vec3 R=reflect(-V,N); float F=.04+.96*pow(1.-max(dot(V,N),0.),5.); float pol=top+bot; col=col*(1.-occ)+glow*(1.-.6*occ);
  vec3 l=pol>.5?min(lab(vW,R),vec3(2.2))*(1.-occ):vec3(.3); col=col*(1.-F*pol)+l*F*mix(.35,.9,pol)*(.72+.28*smoothstep(.02,.2,a.g))*(1.-.7*cut);
  col+=(top+bot)*vec3(.10,.105,.11)*(1.-smoothstep(.0,.22,edge));
  gl_FragColor=vec4(col,1.);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}` });
  const slab = new T.Mesh(new T.BoxGeometry(HX * 2, o.deep, HZ * 2), m); slab.position.y = -o.deep / 2; scene.add(slab);
  const sh = new T.Mesh(new T.PlaneGeometry(HX * 4, HZ * 4), new T.ShaderMaterial({ transparent: true, depthWrite: false, vertexShader: `varying vec2 v; void main(){ v=position.xy; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }`, fragmentShader: `varying vec2 v; void main(){ vec2 q=abs(v)-vec2(${(HX - 6).toFixed(2)},${(HZ - 6).toFixed(2)}); float d=length(max(q,0.))+min(max(q.x,q.y),0.); float a=1.-smoothstep(-10.,24.,d); gl_FragColor=vec4(.10,.13,.16,a*a*.34); }` })); sh.rotation.x = -Math.PI / 2; sh.position.y = -o.deep - 13; sh.renderOrder = -1; scene.add(sh);
  return { slab, u, dispose() { slab.geometry.dispose(); m.dispose(); names.dispose(); under.dispose(); sh.geometry.dispose(); sh.material.dispose(); slab.removeFromParent(); sh.removeFromParent(); } };
}

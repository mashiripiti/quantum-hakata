// The stage of the figures that stand in the air: a floor and a wall of polished granite. The floor mirrors what is above it. The numbers and sources are engraved on the back of the wall.
import * as T from "three"; import { R } from "./stage.js"; import { LAMP } from "./lamp.glsl.js"; import { HIDES } from "./slab.js"; import { mirror } from "./mirror.js";
const FONT = "'STIX Two Text','Times New Roman',serif";
/* o: { x half width, front, wall (z of its face), high, back(g, w, h, font), sign(g, w, h, font) drawn on the face of the wall } */
export function makeNiche(scene, light, o) {
  const XW = o.wide ?? o.x * 2.4;        // the stone runs on beyond the picture; what is engraved keeps to the middle
  const small = Math.min(innerWidth, innerHeight) < 600, W = small ? 1024 : 2048, ink = (w, h, f) => { const c = document.createElement("canvas"); c.width = w; c.height = Math.round(h); const g = c.getContext("2d"), t = new T.CanvasTexture(c); t.colorSpace = T.NoColorSpace; t.anisotropy = 8; const write = () => { g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, c.width, c.height); g.fillStyle = g.strokeStyle = "#fff"; f?.(g, c.width, c.height, FONT); t.needsUpdate = true; light.wake?.(); }; write(); document.fonts?.ready.then(write); Promise.all(["600 20px ", "400 20px ", "italic 400 20px "].map(k => document.fonts?.load?.(k + FONT))).then(write, () => { }); return t; };
  const back = ink(W, W * o.high / o.x / 2, o.back), sign = ink(W, W * o.high / o.x / 2, o.sign), floorSign = ink(W, W * (o.front - o.wall) / o.x / 2, o.floor), rt = new T.WebGLRenderTarget(4, 4, { type: T.HalfFloatType, samples: 2 });
  const u = { ...light.u, uStone: { value: light.stone }, uBack: { value: back }, uSign: { value: sign }, uFloor: { value: floorSign }, uRef: { value: rt.texture }, uRes: { value: new T.Vector2(1, 1) }, uGlow: { value: Array.from({ length: 6 }, () => new T.Vector4()) }, uTone: { value: new T.Vector3(.25, .40, 1) }, uDim: { value: o.dim ?? 1 }, uFringe: { value: new T.Vector4(0, 0, 1, 0) }, uSpot: { value: new T.Vector4(0, 0, 1, 0) }, uBox: { value: Array.from({ length: 4 }, () => new T.Matrix4()) }, uRad: { value: Array.from({ length: 4 }, () => new T.Vector3(1, 1, 1)) }, uOn: { value: [0, 0, 0, 0] }, uBall: { value: Array.from({ length: 4 }, () => new T.Vector4(0, 0, 0, 0)) } };
  const m = new T.ShaderMaterial({ uniforms: u, vertexShader: `varying vec3 vW,vN; void main(){ vec4 w=modelMatrix*vec4(position,1.); vW=w.xyz; vN=normal; gl_Position=projectionMatrix*viewMatrix*w; }`, fragmentShader: `
varying vec3 vW,vN; uniform sampler2D uStone,uBack,uSign,uFloor,uRef; uniform vec2 uRes; uniform vec4 uGlow[6]; uniform vec3 uTone; uniform float uDim; uniform vec4 uFringe,uSpot; uniform mat4 uBox[4]; uniform vec3 uRad[4]; uniform float uOn[4]; uniform vec4 uBall[4];
${LAMP}${HIDES}
const float XW=${XW.toFixed(2)},X=${o.x.toFixed(2)},H=${o.high.toFixed(2)},ZW=${o.wall.toFixed(2)},ZF=${o.front.toFixed(2)};
void main(){
  vec3 N=normalize(vN), V=normalize(cameraPosition-vW); bool fl=N.y>.5&&vW.y<1.&&vW.z>ZW, wall=N.z>.5&&vW.z<ZW+1.&&vW.y>0., rear=N.z<-.5&&vW.z<ZW; vec2 st=abs(N.y)>.5?vW.xz:abs(N.x)>.5?vW.zy:vW.xy;
  vec3 a=texture2D(uStone,st/13.).rgb; a=mix(vec3(.066,.069,.073),a,.72); float occ=0., cut=0.; vec3 l=vec3(.92,.96,1.)*(fl?.62:wall?.34:rear?.74:.6);
  if(fl) l*=.45+.55*smoothstep(0.,34.,vW.z-ZW); if(wall) l*=.55+.45*smoothstep(0.,46.,vW.y);
  vec3 q=uHand-vW; l+=vec3(1.,.98,.95)*uHandOn*(fl||wall?1.:0.)*max(dot(N,normalize(q)),0.)*620./(dot(q,q)+260.);
  for(int i=0;i<6;i++){ if(uGlow[i].w<=0.) continue; vec3 g=uGlow[i].xyz-vW; l+=mix(uTone,vec3(1.),.35)*uGlow[i].w*max(dot(N,normalize(g)),0.)*180./(dot(g,g)+60.); }
  if(wall&&uSpot.w>0.){ float d=distance(vW.xy,uSpot.xy)/uSpot.z; l+=uTone*uSpot.w*(9.*(1.-smoothstep(.82,1.04,d))+1.5*exp(-d*d*.35)); }
  if(wall&&uFringe.x>0.){ float y=vW.y-uFringe.w, e=exp(-vW.x*vW.x/320.)*(exp(-y*y/9.)+.16*exp(-y*y/420.)); l+=uTone*uFringe.x*e*5.2*(.5+.5*cos(uFringe.z*vW.x-uFringe.y)); }
  if(fl){ for(int i=0;i<4;i++) if(uOn[i]>0.) occ+=uOn[i]*hides(vW+vec3(0.,.004,0.),N,uBox[i],uRad[i]); for(int i=0;i<4;i++) if(uBall[i].w>0.){ vec3 b=uBall[i].xyz-vW; float d=length(b); occ+=.62*max(b.y/d,0.)*min(1.,uBall[i].w*uBall[i].w/(d*d)); } occ=clamp(occ,0.,.95); cut=texture2D(uFloor,vec2(.5+vW.x/X*.5,(ZF-vW.z)/(ZF-ZW))).a*.8; }
  bool mid=abs(vW.x)<X; if(!mid) cut=0.; if(wall&&mid) cut=texture2D(uSign,vec2(.5+vW.x/X*.5,vW.y/H)).a*.42; if(rear&&mid) cut=texture2D(uBack,vec2(.5-vW.x/X*.5,vW.y/H)).a*.88;
  vec3 col=a*l*(1.-occ)*uDim; col=mix(col,vec3(.72,.76,.79)*(.55+.45*min(l,vec3(1.4)))*(1.-occ),cut);
  float F=.04+.96*pow(1.-max(dot(V,N),0.),5.);
  if(fl){ vec2 s=gl_FragCoord.xy/uRes, e=1.3/uRes; vec4 r=texture2D(uRef,s)*.32; r+=(texture2D(uRef,s+e*vec2(2.,.7))+texture2D(uRef,s-e*vec2(2.,.7))+texture2D(uRef,s+e*vec2(.7,-2.))+texture2D(uRef,s-e*vec2(.7,-2.)))*.17; float k=min(.62,F*1.5+.05)*(.72+.28*smoothstep(.02,.2,a.g))*(1.-.6*cut); vec3 sky=lab(vW,reflect(-V,N)); sky=min(sky,vec3(1.)); col=col*(1.-k)+(r.rgb+sky*.35*(1.-r.a))*k; }
  else if(wall||rear) col=col*(1.-F)+min(lab(vW,reflect(-V,N)),vec3(2.))*F*(wall?.10:.8)*(1.-.6*cut);
  float ed=rear||wall?min(XW-abs(vW.x),H-vW.y):fl?min(XW-abs(vW.x),ZF-vW.z):9.; col+=vec3(.12,.125,.13)*(1.-smoothstep(0.,.25,ed)); gl_FragColor=vec4(col,1.);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}` });
  const box = (w, h, d, x, y, z) => { const b = new T.Mesh(new T.BoxGeometry(w, h, d), m); b.position.set(x, y, z); scene.add(b); return b; }, T0 = 4, floor = box(XW * 2, T0, o.front - o.wall, 0, -T0 / 2, (o.front + o.wall) / 2), wall = box(XW * 2, o.high + T0, T0, 0, (o.high - T0) / 2, o.wall - T0 / 2);
  const sh = new T.Mesh(new T.PlaneGeometry(XW * 2.6, o.x * 5), new T.ShaderMaterial({ transparent: true, depthWrite: false, vertexShader: `varying vec2 v; void main(){ v=position.xy; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }`, fragmentShader: `varying vec2 v; void main(){ vec2 q=abs(v)-vec2(${(XW - 5).toFixed(1)},${((o.front - o.wall) / 2 - 5).toFixed(1)}); float d=length(max(q,0.))+min(max(q.x,q.y),0.); float a=1.-smoothstep(-10.,22.,d); gl_FragColor=vec4(.10,.13,.16,a*a*.36); }` })); sh.rotation.x = -Math.PI / 2; sh.position.set(0, -T0 - 1, (o.front + o.wall) / 2 - 2); sh.renderOrder = -1; scene.add(sh);
  return { u, floor, wall,
    /* the mirror picture, drawn before the picture itself */
    before(r, w, h, cam) { const a = w >> 1, b = h >> 1; if (rt.width < a || rt.height < b) rt.setSize(Math.max(a, rt.width), Math.max(b, rt.height)); u.uRes.value.set(rt.width * 2, rt.height * 2); if (cam.position.y < 0 || cam.position.z < o.wall) return; floor.visible = sh.visible = false; scene.scale.y = -1; scene.updateMatrixWorld(); rt.viewport.set(0, 0, a, b); rt.scissorTest = false; r.setRenderTarget(rt); r.clear(); mirror.value = -1; r.render(scene, cam); mirror.value = 1; scene.scale.y = 1; scene.updateMatrixWorld(); floor.visible = sh.visible = true; },
    dispose() { [floor, wall, sh].forEach(k => { k.geometry.dispose(); k.removeFromParent(); }); m.dispose(); sh.material.dispose(); [back, sign, floorSign].forEach(t => t.dispose()); rt.dispose(); } };
}

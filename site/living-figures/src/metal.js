// Metal by the light of one lamp. The lamp is a warm disc held in the hand; it is seen in every polished edge, drawn out across the turning marks, and thrown from plate to plate. Nothing else shines.
import * as T from "three"; import { small } from "./stage.js"; import { mirror } from "./mirror.js"; import { HIDES } from "./slab.js";
/* plates: the round plates that the metal mirrors, as [height of the upper face, thickness, radius] */
export function makeMetal(plates, { cans = 0 } = {}) {
  const N = plates.length, u = { uMir: mirror, uLamp: { value: new T.Vector3(40, 190, 90) }, uPower: { value: .12 }, uWarm: { value: new T.Vector3(1.0, .80, .56) }, uFaint: { value: .0035 }, uMap: { value: null }, uMat: { value: new T.Matrix4() }, uPlate: { value: plates.map(p => new T.Vector3(...p)) }, uShow: { value: 1 }, uCan: { value: new T.Vector3(0, 0, 0) }, uFog: { value: 0 } };
  const Q = small ? 1024 : 2048, rt = new T.WebGLRenderTarget(Q, Q, { type: T.UnsignedByteType, depthTexture: new T.DepthTexture(Q, Q) }); u.uMap.value = rt.depthTexture; const eye = new T.PerspectiveCamera(100, 1, 6, 520), black = new T.MeshBasicMaterial({ colorWrite: false, side: T.DoubleSide });
  const mat = (o = {}) => new T.ShaderMaterial({ side: o.side ?? T.DoubleSide, uniforms: { ...u, uTwitch: { value: 0 }, uStone: { value: o.stone || null }, uGranite: { value: o.stone ? 1 : 0 }, uBox: { value: [0, 1, 2, 3].map(() => new T.Matrix4()) }, uRad: { value: [0, 1, 2, 3].map(() => new T.Vector3(1, 1, 1)) }, uOn: { value: 0 } }, vertexShader: `
attribute vec4 aGrain,aMetal; attribute vec2 aSkin; varying vec3 vW,vN,vG,vF; varying vec3 vS; uniform float uMir,uTwitch;
void main(){ vec4 w=modelMatrix*vec4(position,1.); w.xyz+=uTwitch*vec3(.8,.15,.5)*sin(w.y*.031+.6)*smoothstep(243.,225.,w.y); vW=w.xyz; vN=mat3(modelMatrix)*normal.xyz; vG=mat3(modelMatrix)*aGrain.xyz; vF=aMetal.rgb; vS=vec3(aSkin,aMetal.a); w.y*=uMir; gl_Position=projectionMatrix*viewMatrix*w; }`, fragmentShader: `
varying vec3 vW,vN,vG,vF; varying vec3 vS; uniform vec3 uLamp,uWarm,uCan; uniform float uPower,uFaint,uShow,uGranite,uOn; uniform sampler2D uStone; uniform mat4 uBox[4]; uniform vec3 uRad[4]; uniform sampler2D uMap; uniform mat4 uMat; uniform vec3 uPlate[${N}];
const float PI=3.14159;
float h1(float n){ return fract(sin(n*91.3458)*47453.5453); } float n1(float x){ float i=floor(x), f=fract(x); f=f*f*(3.-2.*f); return mix(h1(i),h1(i+1.),f); }
float h2(vec2 p){ p=fract(p*vec2(127.31,311.7)); p+=dot(p,p+34.23); return fract(p.x*p.y); } float n2(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y); }
/* the share of the lamp that reaches a point: the lamp's own depth picture, four soft looks */
float pc(vec2 u,float z){ vec2 q=u*${Q}.-.5,f=fract(q),b=(floor(q)+.5)/${Q}.; float e=1./${Q}.; vec4 k=vec4(step(z,texture2D(uMap,b).r),step(z,texture2D(uMap,b+vec2(e,0.)).r),step(z,texture2D(uMap,b+vec2(0.,e)).r),step(z,texture2D(uMap,b+vec2(e,e)).r)); return mix(mix(k.x,k.y,f.x),mix(k.z,k.w,f.x),f.y); }
float seen(vec3 p,vec3 n){ vec4 q=uMat*vec4(p+n*.35,1.); if(q.w<=0.) return 1.; vec3 s=q.xyz/q.w*.5+.5; if(any(lessThan(s.xy,vec2(.002)))||any(greaterThan(s.xy,vec2(.998)))) return 1.; float a=6.28318*h2(gl_FragCoord.xy), r=1.7/${Q}., b=.0006+.0012/max(q.w,1.)*0., v=0.; mat2 R=mat2(cos(a),sin(a),-sin(a),cos(a)); v=pc(s.xy+R*vec2(r,0.),s.z-b)+pc(s.xy+R*vec2(-r*.5,r*.87),s.z-b)+pc(s.xy+R*vec2(-r*.5,-r*.87),s.z-b); return v/3.; }
float fall(float d2){ return 13000./(d2+260.); }
/* what a mirror sees in the direction d: first the plates, lit by the same lamp, then the dim room */
vec3 around(vec3 p,vec3 d){ float best=1e5, cov=0.; vec3 c=vec3(0.); if(uShow>.5&&abs(d.y)>.001) for(int i=0;i<${N};i++){ float y=d.y>0.?uPlate[i].x-uPlate[i].y:uPlate[i].x, t=(y-p.y)/d.y; if(t<.25||t>best) continue; vec2 q=p.xz+d.xz*t; float k=smoothstep(-1.,1.,(uPlate[i].z-length(q))/(.35+t*.16)); if(k<.01) continue; best=t; cov=k*smoothstep(.02,.10,abs(d.y)); vec3 l=uLamp-vec3(q.x,y,q.y); float e=max(0.,l.y*(d.y>0.?-1.:1.))/length(l); vec3 g=i==0?vec3(.55,.53,.50):i==1?vec3(.74,.74,.74):vec3(1.,.70,.28); c=g*(uWarm*uPower*fall(dot(l,l))*(.16+.75*e)*.52+uFaint*8.); }
  float up=d.y*.5+.5; return mix(vec3(.50,.60,.78)*uFaint*(1.2+5.*up*up)+uWarm*uPower*.010*(1.+d.z),c,cov); }
${HIDES}
void main(){
  vec3 N=normalize(vN), V=normalize(cameraPosition-vW); if(dot(N,V)<0.) N=-N; vec3 G=normalize(vG-N*dot(N,vG)+1e-5), B=cross(N,G); float metal=vS.z, rough=vS.x, an=vS.y; vec3 F0=vF; float occ=0.; if(uGranite>.5){ vec2 st=abs(N.y)>.5?vW.xz:abs(N.x)>.5?vW.zy:vW.xy; vec3 a=texture2D(uStone,st/13.).rgb; F0=mix(vec3(.066,.069,.073),a,.72)*.8; rough=.16+.2*a.g; an=0.; if(uOn>0.&&N.y>.5) for(int i=0;i<4;i++) occ+=uOn*hides(vW+vec3(0.,.004,0.),N,uBox[i],uRad[i]); occ=clamp(occ,0.,.96); }
  /* turning and brushing marks: fine changes of slope across the grain */
  float px=length(fwidth(vW)); float across=dot(vW,B)*0.; vec2 rad=vW.xz; float ring=abs(N.y)>.6?length(rad):vW.y; float k=(1.-smoothstep(.02,.16,px))*an; float s1=(n1(ring*46.)-.5)*.10+(n1(ring*131.)-.5)*.09; vec3 N0=normalize(N+B*s1*k*.25); N=normalize(N+B*s1*k); rough=clamp(rough+(n2(vW.xz*.35+vW.y*.21)-.5)*.10,.06,1.);
  vec3 l=uLamp-vW; float d2=dot(l,l), d=sqrt(d2); l/=d; float nl=max(dot(N,l),0.), nv=max(dot(N,V),.03), gn=dot(normalize(vN),l)*sign(dot(normalize(vN),V)), sh=nl>0.&&gn>0.?seen(vW,normalize(vN)*sign(dot(normalize(vN),l))*(1.+2.2*(1.-gn)))*smoothstep(0.,.22,gn):0.; vec3 E=uWarm*uPower*fall(d2);
  vec3 H=normalize(l+V); float nh=max(dot(N,H),0.), hv=max(dot(H,V),0.), wide=2.2/d; float a=max(.03,rough*rough), ax=min(1.,a*(1.-.72*an)+wide), ay=min(1.,a*(1.+3.2*an)+wide), hx=dot(H,G)/ax, hy=dot(H,B)/ay, den=hx*hx+hy*hy+nh*nh, D=1./(PI*ax*ay*den*den); float norm=(a*(1.-.72*an))*(a*(1.+3.2*an))/(ax*ay); 
  float vis=.5/(mix(2.*nl*nv,nl+nv,(ax+ay)*.5)+1e-4); vec3 f0=mix(vec3(.04),F0,metal), F=f0+(1.-f0)*pow(1.-hv,5.); vec3 col=E*nl*sh*min(D*vis,60.)*F*mix(.6,1.,norm);
  col+=E*nl*sh*F0*metal*.075; vec3 dif=F0*(1.-metal)*(1.-occ); col*=1.-occ; col+=E*nl*sh*dif/PI*1.6; col+=dif*(uFaint*2.2*(.6+.4*N.y));
  /* a rougher metal gathers from a wider part of the room: three looks */
  vec3 R=reflect(-V,N0); float w=rough*(.55+an*.5); vec3 e=around(vW,R)*.4+around(vW,normalize(R+B*w))*.3+around(vW,normalize(R-B*w))*.3; vec3 Fr=f0+(max(vec3(1.-rough),f0)-f0)*pow(1.-nv,5.); col+=e*Fr*mix(.5,1.,metal);
    gl_FragColor=vec4(col,1.);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}` });
  return { u, mat, eye, rt,
    /* the lamp's own view, once a picture and only when something moved */
    shade(r, scene, target) { const p = u.uLamp.value; eye.position.copy(p); eye.up.set(0, 1, 0); eye.lookAt(target); eye.updateMatrixWorld(); eye.updateProjectionMatrix(); u.uMat.value.multiplyMatrices(eye.projectionMatrix, eye.matrixWorldInverse); const m0 = scene.overrideMaterial; scene.overrideMaterial = black; r.setRenderTarget(rt); rt.viewport.set(0, 0, Q, Q); rt.scissorTest = false; r.clear(); r.render(scene, eye); scene.overrideMaterial = m0; r.setRenderTarget(null); }, dispose() { rt.dispose(); black.dispose(); } };
}

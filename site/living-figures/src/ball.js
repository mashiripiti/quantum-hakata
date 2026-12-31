// Balls of solid glass with an arrow of light inside. Every picture point follows its own ray: it bends on the way in, passes the arrow or meets it, bends again on the way out and finds the stone or the lamps. The three great circles are etched into the surface; the far half of them is seen through the glass, as in any glass ball.
import * as T from "three"; import { LAMP } from "./lamp.glsl.js"; import { mirror } from "./mirror.js";
export function makeBalls(scene, light, list, R, { x, front, wall, high }) {
  const geo = new T.SphereGeometry(R, 128, 80), all = list.map(c => { const u = { ...light.u, uStone: { value: light.stone }, uMir: mirror, uC: { value: c }, uN: { value: new T.Vector3(0, 1, 0) }, uLit: { value: 0 }, uLive: { value: 1 } }, m = new T.ShaderMaterial({ uniforms: u, vertexShader: `varying vec3 vW; uniform float uMir; void main(){ vec4 w=modelMatrix*vec4(position,1.); w.y=abs(w.y); vW=w.xyz; w.y*=uMir; gl_Position=projectionMatrix*viewMatrix*w; }`, side: T.DoubleSide, fragmentShader: `
varying vec3 vW; uniform sampler2D uStone; uniform vec3 uC,uN; uniform float uLit,uLive,uMir;
${LAMP}
const float R=${R.toFixed(3)},X=${x.toFixed(1)},ZF=${front.toFixed(1)},ZW=${wall.toFixed(1)},H=${high.toFixed(1)};
float fres(float c){ float g=sqrt(1.25+c*c), a=(g-c)/(g+c), b=(c*(g+c)-1.)/(c*(g-c)+1.); return clamp(.5*a*a*(1.+b*b),0.,1.); }
vec3 stone(vec2 p){ return mix(vec3(.066,.069,.073),texture2D(uStone,p/13.).rgb,.72)*.86; }
vec3 room(vec3 p,vec3 d){ if(d.z<-.02){ vec2 q=p.xy+d.xy*((ZW-p.z)/d.z); if(q.y>0.&&q.y<H&&abs(q.x)<X) return stone(q)*(.30+.25*smoothstep(0.,46.,q.y)); } if(d.y<-.02){ vec2 q=p.xz+d.xz*(p.y/-d.y); if(abs(q.x)<X&&q.y<ZF&&q.y>ZW){ float k=length(q-uC.xz)/R; return stone(q)*(.35+.6*smoothstep(.2,1.9,k)); } return vec3(.16,.18,.20); } return min(lab(p,d),vec3(4.))*mix(1.,.30,smoothstep(.35,.0,d.y)); }
/* the etched circles: z = 0 (the equator), x = 0 and y = 0 of the qubit */
float etch(vec3 s,float px){ vec3 a=abs(s); float w=max(.055/R,px*.8); float l=min(a.y,min(a.x,a.z)); float k=1.-smoothstep(w*.55,w,l); k=max(k,1.-smoothstep(.030,.036,length(vec3(s.x,abs(s.y)-1.,s.z)))); return k*min(1.,.055/R/w*1.4); }
/* the arrow: a rod and a cone */
float arrow(vec3 p){ float h=dot(p,uN), r=length(p-uN*h), L=R*.90; float rod=max(r-.13,max(-h,h-(L-1.25))); vec2 q=vec2(r,h-(L-1.3)); float cone=max(dot(vec2(q.x,q.y),normalize(vec2(1.3,.50)))-.50*1.3/length(vec2(1.3,.50)),-q.y); return min(min(rod,cone),length(p)-.24); }
void main(){
  vec3 C=cameraPosition*vec3(1.,uMir,1.), d=normalize(vW-C), o=C-uC; float b=dot(o,d), k=max(b*b-dot(o,o)+R*R,1e-4); vec3 p=o+d*(-b-sqrt(k)), N=p/R; float c=max(.001,-dot(d,N)), F=fres(c), px=length(fwidth(p))/R*.7;
  vec3 r=refract(d,N,1./1.5); float len=-2.*dot(p,r); vec3 q=p+r*len; vec3 out1=refract(r,-q/R,1.5); if(dot(out1,out1)<.1) out1=reflect(r,-q/R);
  vec3 col=room(q+uC,out1)*exp(-len*vec3(.018,.007,.005));
  float e2=etch(q/R,px*1.6); col=mix(col,vec3(.60,.72,.86),e2*.55);
  float t=0., hit=0., near=1e3; for(int i=0;i<30;i++){ vec3 s=p+r*t; float a=arrow(s); near=min(near,a); if(a<.008){ hit=1.; break; } t+=a*.92; if(t>len) break; }
  col+=vec3(.16,.26,1.)*(.55+.9*uLit)*exp(-max(near,0.)*1.5)*.42*uLive*(1.-hit);
  if(hit>.5){ vec3 s=p+r*t; vec2 e=vec2(.01,0.); vec3 n=normalize(vec3(arrow(s+e.xyy)-arrow(s-e.xyy),arrow(s+e.yxy)-arrow(s-e.yxy),arrow(s+e.yyx)-arrow(s-e.yyx))); float l=.55+.45*n.y; col=vec3(.10,.17,.90)*(l*1.15+uLit*.9)+vec3(.35,.45,1.)*pow(max(dot(n,-r),0.),3.)*.35+vec3(.9)*pow(max(dot(reflect(r,n),normalize(vec3(-.4,.8,.35))),0.),40.)*.8; }
  vec3 rf=min(lab(p+uC,reflect(d,N)),vec3(5.)); vec3 rd=reflect(d,N); if(rd.y<-.02||rd.z<-.3) rf=room(p+uC,rd); col=col*(1.-F)+rf*F;
  float e1=etch(N,px); col=mix(col,vec3(.80,.88,.97)*(.75+.35*N.y),e1*.72);
  gl_FragColor=vec4(clamp(col,0.,uMir<0.?1.1:6.),1.);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}` }); const o = new T.Mesh(geo, m); o.position.copy(c); o.frustumCulled = false; scene.add(o); return { o, u }; });
  return { all, dispose() { geo.dispose(); all.forEach(b => { b.o.material.dispose(); b.o.removeFromParent(); }); } };
}

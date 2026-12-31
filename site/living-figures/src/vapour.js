// The cold breath of a flask of liquid nitrogen: the air above it is chilled, its water shows as mist, and the mist is heavier than the air, so it rolls over the rim and falls.
import * as T from "three";
export function makeVapour(metal, [x, z], top = 69.6, r = 5.2) {
  const N = 34, g = new T.InstancedBufferGeometry(); g.setAttribute("position", new T.Float32BufferAttribute([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0], 3)); g.setIndex([0, 1, 2, 0, 2, 3]); g.instanceCount = N; g.setAttribute("aK", new T.InstancedBufferAttribute(new Float32Array(Array.from({ length: N }, (_, i) => [i / N, (i * .618034) % 1, (i * .4142 + .2) % 1, (i * .7321) % 1]).flat()), 4));
  const m = new T.ShaderMaterial({ transparent: true, depthWrite: false, blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.OneMinusSrcAlphaFactor, uniforms: { ...metal.u, uT: { value: 0 }, uAt: { value: new T.Vector3(x, top, z) } }, vertexShader: `
attribute vec4 aK; uniform float uT; uniform vec3 uAt; varying vec2 vU; varying float vA,vS; varying vec3 vW;
void main(){ float u=fract(aK.x+uT*.085*(.8+.4*aK.y)), a=aK.y*6.2832+.5*sin(uT*.23+aK.z*6.); float out1=${r.toFixed(1)}*.35+smoothstep(.10,.34,u)*(5.2+3.*aK.z)+u*u*13.; float y=1.6*sin(min(u/.26,1.)*3.14159)*(1.-u)-pow(max(0.,u-.2)/.8,1.45)*(34.+15.*aK.w); vec3 c=uAt+vec3(cos(a)*out1,y,sin(a)*out1); float s=mix(4.6,17.,u); c.x+=.9*sin(uT*.7+aK.w*9.)*u; vec4 v=viewMatrix*vec4(c,1.); v.xy+=position.xy*s; v.z+=1.5; vU=position.xy; vS=aK.z*17.+aK.x*31.; vA=smoothstep(0.,.10,u)*(1.-smoothstep(.50,1.,u)); vW=c; gl_Position=projectionMatrix*v; }`, fragmentShader: `
varying vec2 vU; varying float vA,vS; varying vec3 vW; uniform vec3 uLamp,uWarm; uniform float uPower,uFaint,uT;
float h(vec2 p){ p=fract(p*vec2(127.31,311.7)); p+=dot(p,p+34.23); return fract(p.x*p.y); } float n(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y); }
void main(){ float d=dot(vU,vU); if(d>1.) discard; vec2 q=vU*1.1+vS; float k=n(q+vec2(uT*.10,uT*.16))*.55+n(q*2.3-vec2(0.,uT*.22))*.30+n(q*5.1)*.15; float a=vA*(1.-d)*(1.-d)*smoothstep(.12,.95,k)*.30; vec3 l=uLamp-vW; vec3 e=(uWarm*uPower*13000./(dot(l,l)+2600.)*.15+uFaint*2.)*vec3(.95,1.12,1.42); gl_FragColor=vec4(e*a,a*.8);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}` }); const o = new T.Mesh(g, m); o.frustumCulled = false; o.renderOrder = 5; o.userData.skip = true; return o;
}

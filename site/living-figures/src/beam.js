// Lines of light. They are light and not bodies, so they may cross. Each is a strip that faces the eye, with a bright core and a halo.
import * as T from "three"; import { mirror } from "./mirror.js";
export function makeBeams(scene, n, { halo = 5 } = {}) {
  const g = new T.InstancedBufferGeometry(); g.setAttribute("position", new T.Float32BufferAttribute([0, -1, 0, 1, -1, 0, 1, 1, 0, 0, 1, 0], 3)); g.setIndex([0, 1, 2, 0, 2, 3]); g.instanceCount = n; const at = (k, s) => { const a = new T.InstancedBufferAttribute(new Float32Array(n * s), s); a.setUsage(T.DynamicDrawUsage); g.setAttribute(k, a); return a; }, A = at("aA", 4), B = at("aB", 4), C = at("aC", 4);
  const m = new T.Mesh(g, new T.ShaderMaterial({ transparent: true, depthWrite: false, side: T.DoubleSide, blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.OneMinusSrcAlphaFactor, blendSrcAlpha: T.OneFactor, blendDstAlpha: T.OneMinusSrcAlphaFactor, uniforms: { uMir: mirror, uHalo: { value: halo } }, vertexShader: `
attribute vec4 aA,aB,aC; varying vec2 vP; varying vec4 vC; varying float vLen,vRad; uniform float uHalo,uMir;
void main(){ vec4 a=viewMatrix*vec4(aA.x,aA.y*uMir,aA.z,1.), b=viewMatrix*vec4(aB.x,aB.y*uMir,aB.z,1.); vec3 d=b.xyz-a.xyz; float l=length(d); d/=max(l,1e-4); float r=mix(aA.w,aB.w,position.x); vec3 p=mix(a.xyz,b.xyz,position.x); vec3 s=normalize(cross(d,-p)+vec3(1e-6)); float e=r*uHalo; p+=s*position.y*e+d*(position.x*2.-1.)*e; vP=vec2(position.x*(l+2.*e)-e,position.y*e); vC=aC; vLen=l; vRad=r; gl_Position=aC.a<=.001?vec4(2.,2.,2.,1.):projectionMatrix*vec4(p,1.); }`, fragmentShader: `
varying vec2 vP; varying vec4 vC; varying float vLen,vRad; uniform float uHalo; void main(){ float x=max(max(-vP.x,vP.x-vLen),0.), d=length(vec2(x,vP.y))/vRad, w=fwidth(vP.y)/vRad; float core=1.-smoothstep(1.-w,1.+w,d), h=exp(-d*d/(uHalo*uHalo*.16))*(1.-smoothstep(uHalo*.8,uHalo,d)); vec3 c=mix(vC.rgb,vec3(1.),.55*core)*(core*1.05+h*.34)*vC.a; gl_FragColor=vec4(c,core*vC.a*.85);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}` })); m.frustumCulled = false; m.renderOrder = 4; scene.add(m);
  return { mesh: m, set(i, a, b, ra, rb, c, k) { A.setXYZW(i, a.x, a.y, a.z, ra); B.setXYZW(i, b.x, b.y, b.z, rb); C.setXYZW(i, c[0], c[1], c[2], k); A.needsUpdate = B.needsUpdate = C.needsUpdate = true; }, dispose() { g.dispose(); m.material.dispose(); m.removeFromParent(); } };
}

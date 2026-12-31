// The light of the figures as a formula: a dim laboratory, one large soft lamp overhead, two strips at the sides, and one lamp that follows the visitor's hand.
export const LAMP = `
uniform vec3 uHand; uniform float uHandOn;
float soft(float d,float w){ return 1.-smoothstep(-w,w,d); }
/* a rectangular lamp seen from p in the direction d; c its centre, u and v its half sides */
float pane(vec3 p,vec3 d,vec3 c,vec3 u,vec3 v,float w){ vec3 n=normalize(cross(u,v)); float k=dot(d,n); if(abs(k)<1e-4) return 0.; float t=dot(c-p,n)/k; if(t<=0.) return 0.; vec3 h=p+d*t-c; float a=abs(dot(h,u))/dot(u,u), b=abs(dot(h,v))/dot(v,v); return soft(a-1.,w)*soft(b-1.,w); }
vec3 lab(vec3 p,vec3 d){
  vec3 c=mix(vec3(1.02,1.06,1.10),vec3(.17,.182,.195),smoothstep(-.02,.62,d.y));
  c+=vec3(.9,.94,1.)*.9*pane(p,d,vec3(-34.,92.,-96.),vec3(58.,0.,0.),vec3(0.,16.,30.),.35);
  c+=vec3(1.,.985,.96)*3.4*pane(p,d,vec3(-104.,34.,10.),vec3(0.,0.,62.),vec3(0.,15.,0.),.22);
  c+=vec3(.92,.96,1.)*2.0*pane(p,d,vec3(112.,30.,-10.),vec3(0.,0.,52.),vec3(0.,9.,0.),.22);
  c+=vec3(.95,.975,1.)*1.1*pane(p,d,vec3(0.,24.,118.),vec3(80.,0.,0.),vec3(0.,7.,0.),.3);
  if(uHandOn>0.){ vec3 l=uHand-p; float a=acos(clamp(dot(normalize(l),d),-1.,1.))*length(l); c+=vec3(1.,.99,.97)*uHandOn*(5.*exp(-a*a/34.)+.55*exp(-a*a/420.)); }
  return c; }
`;

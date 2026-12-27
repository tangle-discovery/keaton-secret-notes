/* A note is the drawing itself, as capital letters. Typed words travel as words, which is much shorter. Points on a grid of .04 of a Keaton,
   each written as the step from the one before (Rice codes), then the bits as one big number in base 26.
   BUSTER opens it, STOP closes it, twelve bits check it. */
const Note=(()=>{
const Q=.04,AZ=65;
const rdp=(p,e)=>{if(p.length<3)return p.slice();const keep=new Uint8Array(p.length);keep[0]=keep[p.length-1]=1;const st=[[0,p.length-1]];
  while(st.length){const [i,j]=st.pop(),a=p[i],b=p[j],dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy);let m=0,k=-1;for(let n=i+1;n<j;n++){const d=l<1e-6?Math.hypot(p[n][0]-a[0],p[n][1]-a[1]):Math.abs((p[n][0]-a[0])*dy-(p[n][1]-a[1])*dx)/l;if(d>m){m=d;k=n;}}if(m>e){keep[k]=1;st.push([i,k],[k,j]);}}
  return p.filter((_,i)=>keep[i]);};
const sum=s=>{let h=7;for(const c of s)h=(h*131+(c==='1'?1:2))%4093;return h;};
const bin=(v,n)=>v.toString(2).padStart(n,'0');
const zig=v=>v<0?-2*v-1:2*v,zag=v=>v&1?-(v+1)/2:v/2;
const rice=(v,k)=>'1'.repeat(v>>k)+'0'+(k?bin(v&((1<<k)-1),k):'');
const gam=v=>{const b=(v+1).toString(2);return '0'.repeat(b.length-1)+b;};
const pack=(S,colour,tol)=>{let px=0,py=0;const G=S.map(s=>{const o=[];for(const p of s.dot?[[s.x,s.y]]:rdp(s.p,tol)){const x=Math.round(p[0]/Q),y=Math.round(p[1]/Q),l=o[o.length-1];if(!l||l[0]!==x||l[1]!==y)o.push([x,y]);}return o;});
  const bx=Math.min(...G.map(g=>Math.min(...g.map(p=>p[0])))),by=Math.min(...G.map(g=>Math.min(...g.map(p=>p[1]))));
  let best=null;for(let k=1;k<7;k++){px=py=0;let b='0'+bin(colour,3)+bin(k,3)+gam(G.length-1);for(const g of G){b+=gam(g.length-1);g.forEach(([x,y],i)=>{x-=bx;y-=by;const r=i?k:Math.min(7,k+2);b+=rice(zig(x-px),r)+rice(zig(y-py),r);px=x;py=y;});}if(!best||b.length<best.length)best=b;}
  return best;};
const letters=b=>{let n=BigInt('0b1'+b+bin(sum(b),12)),t='';while(n){t=String.fromCharCode(AZ+Number(n%26n))+t;n/=26n;}return 'BUSTER '+t.match(/.{1,5}/g).join(' ')+' STOP';};
const write=(S,colour)=>{let b;for(const tol of [.035,.05,.08,.12,.18,.26]){b=pack(S,colour,tol);if(b.length<=2800)break;}return letters(b);};
const words=(txt,colour)=>letters('1'+bin(colour,3)+[...txt].map(c=>{const v=c.codePointAt(0);return v<127?bin(v,7):bin(127,7)+bin(v,21);}).join(''));
const open=t=>{let n=0n;for(const c of t)n=n*26n+BigInt(c.charCodeAt(0)-AZ);const s=n.toString(2).slice(1),b=s.slice(0,-12);if(s.length<24||bin(sum(b),12)!==s.slice(-12))return null;
  let i=0;const take=n=>{if(i+n>b.length)throw 0;const v=parseInt(b.slice(i,i+n),2);i+=n;return v;},rg=()=>{let z=0;while(take(1)===0)if(++z>16)throw 0;return ((1<<z)|(z?take(z):0))-1;},rr=k=>{let q=0;while(take(1))if(++q>4000)throw 0;return (q<<k)|(k?take(k):0);};
  try{if(take(1)){const colour=take(3)%5;let t='';while(i<b.length){let v=take(7);if(v===127)v=take(21);if(v<32||v>0x10ffff||t.length>220)throw 0;t+=String.fromCodePoint(v);}return t.trim()?{words:t,colour}:null;}
    const colour=take(3)%5,k=take(3),N=rg()+1,out=[];let x=0,y=0;if(N>600)throw 0;for(let a=0;a<N;a++){const n=rg()+1,s=[];for(let j=0;j<n;j++){const r=j?k:Math.min(7,k+2);x+=zag(rr(r));y+=zag(rr(r));if(Math.abs(x)>9000||Math.abs(y)>9000)throw 0;s.push([x*Q,y*Q]);}out.push(s);}return i===b.length?{strokes:out,colour}:null;}catch(_){return null;}};
// Spaces, line breaks and whatever is written round it don't matter.
// null: there is no note in this. false: there was one, and part of it is gone.
const read=txt=>{txt=String(txt).slice(0,20000);const u=txt.toUpperCase().replace(/[^A-Z]/g,'');let tries=0;
  for(let a=u.indexOf('BUSTER');a>=0;a=u.indexOf('BUSTER',a+1))for(let z=u.indexOf('STOP',a+6);z>=0;z=u.indexOf('STOP',z+1)){if(++tries>40)return false;const n=open(u.slice(a+6,z));if(n)return n;}
  return /BUSTER(\s+[A-Z]{5}){2}|BUSTER[A-Z]{12}|(\b[A-Z]{5}\s+){3}/.test(txt)?false:null;};
// the letters keep only the points where the line bends. This puts the bend back: a smooth line through all of them, sharp only at real corners.
// Whatever was dropped lay close to the straight line between two points, so the curve may not stray further than that either.
const round=p=>{const n=p.length;if(n<3)return p;const d=[],l=[];for(let i=0;i<n-1;i++){const x=p[i+1][0]-p[i][0],y=p[i+1][1]-p[i][1],h=Math.hypot(x,y)||1e-6;l.push(h);d.push([x/h,y/h]);}
  const tan=(i,side)=>{if(!i||i===n-1){const c=i?d[n-2]:d[0],q=i?tan(n-2,1):tan(1,0),m=2*(q[0]*c[0]+q[1]*c[1]);return [m*c[0]-q[0],m*c[1]-q[1]];}const a=d[i-1],b=d[i];if(a[0]*b[0]+a[1]*b[1]<.5)return side?b:a;const u=l[i],v=l[i-1],x=a[0]*u+b[0]*v,y=a[1]*u+b[1]*v,h=Math.hypot(x,y)||1;return [x/h,y/h];};
  const o=[];for(let i=0;i<n-1;i++){const A=tan(i,1),B=tan(i+1,0),h=l[i],m=Math.max(1,Math.ceil(h/.1));const D=d[i],side=q=>q[1]*D[0]-q[0]*D[1],sa=side(A)*h,sb=side(B)*h,off=t=>(t*t*t-2*t*t+t)*sa+(t*t*t-t*t)*sb;let w=0;for(let k=1;k<12;k++)w=Math.max(w,Math.abs(off(k/12)));const f=w>.045?.045/w:1;
    for(let k=0;k<m;k++){const t=k/m,v=off(t)*f;o.push([p[i][0]+D[0]*h*t-D[1]*v,p[i][1]+D[1]*h*t+D[0]*v]);}}o.push(p[n-1]);return o;};
return {write,words,read,round};
})();

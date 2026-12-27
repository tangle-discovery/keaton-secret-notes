import {readFileSync} from 'fs';const Note=new Function(readFileSync(new URL('codec.js',import.meta.url),'utf8')+';return Note')();
const seed=+process.argv[2],N=+process.argv[3];const rnd=(s=>()=>(s=(s*16807)%2147483647)/2147483647)(seed);
let bad=0,worst=0,lens=[],tries=0,caught=0,wrong=0,unsaid=0,bent=0;
const seg=(p,a,b)=>{const dx=b[0]-a[0],dy=b[1]-a[1],l=dx*dx+dy*dy,t=l?Math.max(0,Math.min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/l)):0;return Math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy);};
for(let i=0;i<N;i++){const S=[];const m=1+(rnd()*9|0);let x=0,y=0;for(let a=0;a<m;a++){const s=[];x+=rnd()*2;y=(rnd()-.5)*3;let h=rnd()*6;const c=rnd()<.15?1:10+(rnd()*90|0);for(let k=0;k<c;k++){h+=(rnd()-.5)*.6;x+=Math.cos(h)*.08;y+=Math.sin(h)*.08;s.push([x,y]);}S.push(c===1?{dot:true,x,y,p:s}:{p:s});}
 const t=Note.write(S,i%5),r=Note.read('> hi there\n'+t.toLowerCase().replace(/(.{40})/g,'$1\n')+'\nsent from my phone');lens.push(t.length);
 if(!r||r.colour!==i%5||r.strokes.length!==S.length){bad++;continue;}
 // where the grid was moved to: take the best shift, then the furthest any point has strayed
 const off=[0,1].map(j=>{const d=S.map((s,a)=>r.strokes[a][0][j]-s.p[0][j]);return d.reduce((a,b)=>a+b,0)/d.length;});
 S.forEach((s,a)=>{for(const q of Note.round(r.strokes[a])){let d=1e9;const P=s.p.map(p=>[p[0]+off[0],p[1]+off[1]]);for(let k=0;k<Math.max(1,P.length-1);k++)d=Math.min(d,seg(q,P[k],P[Math.min(k+1,P.length-1)]));bent=Math.max(bent,d);}});
 S.forEach((s,a)=>s.p.forEach(p=>{const q=[p[0]+off[0],p[1]+off[1]],R=r.strokes[a];let d=1e9;for(let k=0;k<Math.max(1,R.length-1);k++)d=Math.min(d,seg(q,R[k],R[Math.min(k+1,R.length-1)]));worst=Math.max(worst,d);}));
 const core=t.slice(7,-5).replace(/ /g,'');for(let k=0;k<10;k++){const p=rnd()*core.length|0;let d=k%2?core.slice(0,p)+core.slice(p+1+(rnd()*6|0)):core.slice(0,p)+String.fromCharCode(65+(rnd()*26|0))+core.slice(p+1);if(d===core)continue;tries++;const q=Note.read('BUSTER '+d.match(/.{1,5}/g).join(' ')+' STOP');if(q===false)caught++;else if(q)wrong++;else unsaid++;}}
lens.sort((a,b)=>a-b);console.log(JSON.stringify({seed,N,bad,worst:+worst.toFixed(3),bent:+bent.toFixed(3),median:lens[N>>1],max:lens[N-1],damaged:tries,caught,ranAnyway:wrong,unsaid}));
{const P=[];for(let i=0;i<=60;i++)P.push([0,i*.1]);for(let i=1;i<=40;i++)P.push([i*.1,6]);for(let k=0;k<7;k++){const Q=P.map(p=>p.slice());for(let i=1;i<P.length-1;i++)for(const j of [0,1])P[i][j]=(Q[i-1][j]+2*Q[i][j]+Q[i+1][j])/4;}
const R=Note.round(Note.read(Note.write([{p:P}],0)).strokes[0]);let w=0;for(const q of R){let d=1e9;for(let k=0;k<P.length-1;k++)d=Math.min(d,seg([q[0]-R[0][0],q[1]-R[0][1]],P[k],P[k+1]));w=Math.max(w,d);}console.log('a straight L strays by',w.toFixed(3),'of a Keaton');}
if(seed===1)console.log(['hello buster, stop','Buster Keaton could not stop running and then he had to STOP','BUSTER KEATON STOP','BUSTER ABCDE FGHIJ','',"BUSTER "+"Z".repeat(19000)+" STOP"].map(v=>{const t0=Date.now();const r=Note.read(v);return JSON.stringify(r)+' '+(Date.now()-t0)+'ms';}).join(' | '));
// words travel as words
{const A=[...' abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!?.,-&\'éüñÅ'];let ok=0,longest=0;for(let i=0;i<N;i++){const w=('x'+Array.from({length:1+rnd()*38|0},()=>A[rnd()*A.length|0]).join('')).trim().replace(/ +/g,' '),t=Note.words(w,i%5),r=Note.read('Buster Keaton has a note for you. Press Paste a note, then paste all of this.\n\n'+t);longest=Math.max(longest,t.length);if(r&&r.words===w&&r.colour===i%5)ok++;}console.log(JSON.stringify({seed,words:N,ok,longest}));}

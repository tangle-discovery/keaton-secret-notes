(()=>{const L=(...p)=>{const o=[];for(let i=1;i<p.length;i++)for(let k=0;k<12;k++)o.push([p[i-1][0]+(p[i][0]-p[i-1][0])*k/12,p[i-1][1]+(p[i][1]-p[i-1][1])*k/12]);o.push(p[p.length-1]);return o;};
const board=[];for(let i=0;i<=80;i++){const x=i/80;board.push([-.5+9.6*x,.15+.95*x*x*x-1.35*Math.max(0,x-.72)**2/.0784*.9]);}
const S=[L([0,.7],[0,6.4]),L([1.7,6.4],[1.7,.7]),L([.15,5.5],[1.55,5.5]),L([1.55,4.3],[.15,4.3]),L([.15,3.1],[1.55,3.1]),L([1.55,1.9],[.15,1.9]),board];
const t=Note.write(Course.build(S,3).S,2);return t.length+' '+t;})()

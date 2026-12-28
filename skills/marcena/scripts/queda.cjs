// Física da palavra que despenca e derruba um objeto. Grava queda.json a 60 quadros por segundo.
// uso (dentro da pasta do projeto): node queda.cjs caiu [larguraMaxima=2.6] [semente=1]
const C=require(require.resolve('cannon-es',{paths:[process.cwd()]})),fs=require('fs');
const G=JSON.parse(fs.readFileSync('glifos.json')),L0=[...process.argv[2].replace(/ /g,'')],larg=+(process.argv[3]||2.6);let sm=+(process.argv[4]||1);
const rnd=()=>{sm=(sm*16807)%2147483647;return sm/2147483647-.5};for(let i=0;i<5;i++)rnd();
const tot0=L0.reduce((a,c)=>a+G[c].adv,0),S=Math.min(larg/tot0,.0014),prof=.34;
const w=new C.World({gravity:new C.Vec3(0,-22,0)});w.defaultContactMaterial.restitution=.22;w.defaultContactMaterial.friction=.45;
const ch=new C.Body({mass:0,shape:new C.Plane()});ch.quaternion.setFromEuler(-Math.PI/2,0,0);w.addBody(ch);
const alvo=new C.Body({mass:3,shape:new C.Box(new C.Vec3(.75,1.56,.09)),position:new C.Vec3(0,1.56,0)});w.addBody(alvo); // celular de tres.js
let X=-tot0*S/2;const Ls=L0.map(c=>{const b=G[c].b,hw=(b[2]-b[0])/2*S,hh=(b[3]-b[1])/2*S,cx=X+(b[0]+b[2])/2*S;X+=G[c].adv*S;
 const o=new C.Body({mass:1.6,shape:new C.Box(new C.Vec3(hw,hh,prof/2)),position:new C.Vec3(cx,4.35+rnd()*.35+hh,1),velocity:new C.Vec3(0,-4,-.25),angularVelocity:new C.Vec3(rnd()*.5,rnd()*.3,rnd()*.9)});w.addBody(o);return o});
const q=[];let hit=null;for(let k=0;k<200;k++){q.push([alvo,...Ls].map(b=>[b.position.x,b.position.y,b.position.z,b.quaternion.x,b.quaternion.y,b.quaternion.z,b.quaternion.w].map(v=>+v.toFixed(4))));
 if(hit===null&&Ls.some(l=>l.velocity.y>-1)){hit=k;alvo.applyImpulse(new C.Vec3(-.8,0,-5.2),new C.Vec3(.3,1.2,0));Ls.forEach((l,i)=>i%3&&l.applyImpulse(new C.Vec3(rnd()*.8,.55,.85),new C.Vec3(0,.3,0)))}
 for(let s=0;s<8;s++)w.step(1/480)}
fs.writeFileSync('queda.json',JSON.stringify({letras:L0,escala:S,prof,batida:hit,q}));console.log('batida em',(hit/60).toFixed(2)+'s','extremos x',Math.min(...Ls.map(l=>l.position.x)).toFixed(2),Math.max(...Ls.map(l=>l.position.x)).toFixed(2));

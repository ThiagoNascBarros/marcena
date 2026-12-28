'use strict';
// Kit 3D sobre three.js r147 (build global). Tudo compõe num canvas 2D: render(cena) desenha por cima do que já está lá.
const V=THREE,R=new V.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});
R.setPixelRatio(1);R.setSize(W,H);R.outputEncoding=V.sRGBEncoding;R.shadowMap.enabled=true;R.shadowMap.type=V.PCFSoftShadowMap;
const cam=new V.PerspectiveCamera(30,W/H,.05,200),col=c=>new V.Color(c).convertSRGBToLinear();
// Câmera quase ortográfica: px = pixels por unidade no alvo. ox/oy deslocam a imagem sem mudar a perspectiva
function rig({tg=[0,0,0],az=0,el=0,px=150,fov=20,ox=0,oy=0}){cam.fov=fov;const d=H/(2*Math.tan(fov*Math.PI/360))/px;cam.position.set(tg[0]+d*Math.sin(az)*Math.cos(el),tg[1]+d*Math.sin(el),tg[2]+d*Math.cos(az)*Math.cos(el));cam.lookAt(...tg);cam.setViewOffset(W,H,-ox,-oy,W,H);cam.updateProjectionMatrix();cam.updateMatrixWorld()}
function mira(pos,alvo,fov=30){cam.clearViewOffset();cam.fov=fov;cam.position.set(...pos);cam.lookAt(...alvo);cam.updateProjectionMatrix();cam.updateMatrixWorld()}
// Onde um ponto 3D cai na tela: use para pôr texto, cursor ou toque em cima do objeto
function proj(X,Y,Z){const v=new V.Vector3(X,Y,Z).project(cam);return[(v.x+1)/2*W,(1-v.y)/2*H]}
function render(s,a=1){R.render(s,cam);x.save();x.globalAlpha*=a;x.drawImage(R.domElement,0,0);x.restore()}
function rrShape(w,h,r){const s=new V.Shape(),X=-w/2,Y=-h/2;s.moveTo(X+r,Y);s.lineTo(X+w-r,Y);s.absarc(X+w-r,Y+r,r,-Math.PI/2,0);s.lineTo(X+w,Y+h-r);s.absarc(X+w-r,Y+h-r,r,0,Math.PI/2);s.lineTo(X+r,Y+h);s.absarc(X+r,Y+h-r,r,Math.PI/2,Math.PI);s.lineTo(X,Y+r);s.absarc(X+r,Y+r,r,Math.PI,Math.PI*1.5);return s}
function uvn(g,w,h){const p=g.attributes.position,u=g.attributes.uv;for(let i=0;i<p.count;i++)u.setXY(i,p.getX(i)/w+.5,p.getY(i)/h+.5);return g}
const cvT=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const t=new V.CanvasTexture(c);t.encoding=V.sRGBEncoding;t.anisotropy=8;return[c.getContext('2d'),t]};
const load=u=>new Promise((r,e)=>new V.TextureLoader().load(u,t=>{t.encoding=V.sRGBEncoding;t.anisotropy=8;r(t)},undefined,()=>e(new Error('imagem não abriu: '+u))));
// Volume a partir de um caminho SVG (letra da fonte ou logo). s = escala, dep = profundidade em unidades do mundo
function volume(d,s,dep,bisel=9){const sh=new V.SVGLoader().parse(`<svg xmlns="http://www.w3.org/2000/svg"><path d="${d}"/></svg>`).paths.flatMap(p=>V.SVGLoader.createShapes(p));const g=new V.ExtrudeGeometry(sh,{depth:dep/s,bevelEnabled:bisel>0,bevelSize:bisel,bevelThickness:bisel*1.3,bevelSegments:3,curveSegments:14});g.scale(s,s,s);g.computeBoundingBox();const b=g.boundingBox;g.translate(-(b.min.x+b.max.x)/2,-(b.min.y+b.max.y)/2,-(b.min.z+b.max.z)/2);return g}
let _env;
function ambiente(){if(_env)return _env;const es=new V.Scene();es.background=col(C.noite);const pan=(c,i,w,h,p)=>{const m=new V.Mesh(new V.PlaneGeometry(w,h),new V.MeshBasicMaterial({color:col(c).multiplyScalar(i),side:2}));m.position.set(...p);m.lookAt(0,0,0);es.add(m)};
 pan('#ffffff',7,5,9,[-8,4,4]);pan(C.claro,5,4,9,[9,2,2]);pan('#ffffff',4,10,3,[0,10,1]);pan(C.vivo,3,10,5,[0,1,-9]);return _env=new V.PMREMGenerator(R).fromScene(es,.03).texture}
const fosco=(c,o={})=>new V.MeshStandardMaterial({color:col(c),roughness:.4,envMapIntensity:.55,...o});
const chapado=(c,o={})=>new V.MeshBasicMaterial({color:col(c),...o});
// Palco com chão que some nas bordas (sem linha de horizonte) e luz com sombra. O fundo é o que você pintar em 2D antes
function palco({chao=C.fundo,forca=2.6}={}){const s=new V.Scene();s.environment=ambiente();const[g,am]=cvT(512,512),q=g.createRadialGradient(256,256,0,256,256,256);q.addColorStop(0,'#fff');q.addColorStop(.3,'#fff');q.addColorStop(1,'#000');g.fillStyle=q;g.fillRect(0,0,512,512);am.encoding=V.LinearEncoding;
 const f=new V.Mesh(new V.PlaneGeometry(26,26),new V.MeshStandardMaterial({color:col(chao),roughness:.62,metalness:.1,envMapIntensity:.25,transparent:true,alphaMap:am}));f.rotation.x=-Math.PI/2;f.receiveShadow=true;s.add(f);
 const sp=new V.SpotLight(0xffffff,forca,40,.5,.8,1.1);sp.position.set(-4,10,8);sp.target.position.set(0,.8,0);sp.castShadow=true;sp.shadow.mapSize.set(2048,2048);sp.shadow.radius=5;sp.shadow.bias=-.0004;s.add(sp,sp.target,new V.AmbientLight(0xffffff,.12));
 const pl=new V.PointLight(col(C.claro),1.2,14,1.6);pl.position.set(2.6,2.6,-2);s.add(pl);s.userData={chao:f,foco:sp,contra:pl};return s}
// Estúdio claro: objetos iluminados por igual e só a sombra no chão, para fundo de papel
function estudio({y=0,sombraA=.12}={}){const s=new V.Scene();s.environment=ambiente();const d=new V.DirectionalLight(0xffffff,1.05);d.position.set(-4,10,5);d.castShadow=true;d.shadow.mapSize.set(2048,2048);Object.assign(d.shadow.camera,{left:-10,right:10,top:10,bottom:-10});d.shadow.radius=8;d.shadow.bias=-.0006;const p=new V.Mesh(new V.PlaneGeometry(60,60),new V.ShadowMaterial({opacity:sombraA}));p.rotation.x=-Math.PI/2;p.position.y=y;p.receiveShadow=true;s.add(d,new V.AmbientLight(0xffffff,.55),p);s.userData={chao:p};return s}
// Celular de 1.5 x 3.12 com tela viva: desenhe em cel.g (1100 x 2373 px) e chame cel.atualiza()
function celular(){const G=new V.Group(),b=new V.ExtrudeGeometry(rrShape(1.46,3.08,.2),{depth:.12,bevelEnabled:true,bevelSize:.02,bevelThickness:.03,bevelSegments:4,curveSegments:16});b.translate(0,0,-.06);const m=new V.Mesh(b,new V.MeshStandardMaterial({color:col('#20242e'),roughness:.28,metalness:.85,envMapIntensity:1.1}));m.castShadow=true;const[g,t]=cvT(1100,2373),tela=new V.Mesh(uvn(new V.ShapeGeometry(rrShape(1.4,3.02,.17),16),1.4,3.02),new V.MeshBasicMaterial({map:t}));tela.position.z=.092;G.add(m,tela);
 return{obj:G,g,atualiza:()=>{t.needsUpdate=true},yTela:py=>1.51-py/2373*3.02}}
// Placa grossa com textura no topo, deitada. pinta(g) desenha em 1200 x 1200
function placa(pinta,cor,L=3.5){const[g,t]=cvT(1200,1200);pinta(g);t.needsUpdate=true;const G=new V.Group(),eg=new V.ExtrudeGeometry(rrShape(L-.06,L-.06,.3),{depth:.14,bevelEnabled:true,bevelSize:.03,bevelThickness:.03,bevelSegments:3,curveSegments:14});eg.translate(0,0,-.17);const b=new V.Mesh(eg,fosco(cor,{transparent:true,envMapIntensity:.6}));b.castShadow=b.receiveShadow=true;const f=new V.Mesh(uvn(new V.ShapeGeometry(rrShape(L-.04,L-.04,.29),14),L,L),new V.MeshStandardMaterial({map:t,transparent:true,roughness:.55,envMapIntensity:.25}));f.position.z=.002;f.receiveShadow=true;G.add(b,f);G.rotation.x=-Math.PI/2;const O=new V.Group();O.add(G);
 return{obj:O,opacidade:a=>{b.material.opacity=f.material.opacity=a;b.material.depthWrite=f.material.depthWrite=a>.6;b.castShadow=a>.6}}}
// Cartão com imagem (proporção w:h) e sombra solta atrás. Controle a transparência com cartao.opacidade(a)
function cartao(tex,w=4,h=2,r=.09){const g=new V.Group(),m=new V.Mesh(uvn(new V.ShapeGeometry(rrShape(w,h,r),8),w,h),new V.MeshBasicMaterial({map:tex,transparent:true}));const[c,st]=cvT(256,160);c.filter='blur(16px)';c.fillStyle='rgba(0,0,0,.5)';c.fillRect(40,40,176,80);st.needsUpdate=true;const s=new V.Mesh(new V.PlaneGeometry(w*1.45,h*1.95),new V.MeshBasicMaterial({map:st,transparent:true,depthWrite:false}));s.position.set(.05,-h*.11,-.03);g.add(m,s);
 return{obj:g,opacidade:a=>{m.material.opacity=a;s.material.opacity=a*.55},ordem:o=>g.traverse(k=>k.renderOrder=o)}}
// Palavra que despenca: usa glifos.json (scripts/glifos.py) e queda.json (scripts/queda.cjs)
async function palavraCaindo(cor=C.papel,lado=C.claro){const[G,F]=await Promise.all(['glifos.json','queda.json'].map(u=>fetch(u).then(r=>{if(!r.ok)throw new Error('falta '+u);return r.json()})));
 const ms=F.letras.map(c=>{const m=new V.Mesh(volume(G[c].d,F.escala,F.prof),[fosco(cor,{roughness:.35}),fosco(lado)]);m.castShadow=m.receiveShadow=true;return m});
 const poe=(o,a,b,f)=>{o.position.set(lerp(a[0],b[0],f),lerp(a[1],b[1],f),lerp(a[2],b[2],f));o.quaternion.set(...a.slice(3)).slerp(new V.Quaternion(...b.slice(3)),f)};
 // tb = instante em que a primeira letra bate no chão. alvo = objeto derrubado (o celular)
 return{objs:ms,anima(t,tb,alvo){const k=(t-tb+F.batida/60)*60,on=k>=0;ms.forEach(m=>m.visible=on);if(!on)return false;const i=cl(Math.floor(k),0,F.q.length-2),f=cl(k-i),a=F.q[i],b=F.q[i+1];if(alvo)poe(alvo,a[0],b[0],f);ms.forEach((m,n)=>poe(m,a[n+1],b[n+1],f));return true}}}

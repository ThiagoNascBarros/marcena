'use strict';
const W=MARCA.largura||1080,H=MARCA.altura||1920,cv=document.getElementById('c'),x=cv.getContext('2d',{alpha:false});
// Cores e fontes vêm de marca.json, carregado em projeto.js como MARCA
const C=MARCA.cores;
const cl=(v,a=0,b=1)=>v<a?a:v>b?b:v,lerp=(a,b,p)=>a+(b-a)*p,seg=(t,a,b)=>cl((t-a)/(b-a));
const E={o:p=>1-Math.pow(1-p,3),o5:p=>1-Math.pow(1-p,5),i:p=>p*p*p,io:p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2,
 x:p=>p>=1?1:1-Math.pow(2,-10*p),ix:p=>p<=0?0:Math.pow(2,10*p-10),iox:p=>p<=0?0:p>=1?1:p<.5?Math.pow(2,20*p-10)/2:(2-Math.pow(2,-20*p+10))/2,
 b:p=>{const c=1.70158;return 1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2)},
 s:p=>p<=0?0:p>=1?1:1-Math.exp(-6.5*p)*Math.cos(9.5*p)};
const mix=(a,b,p)=>{const f=s=>[1,3,5].map(i=>parseInt(s.substr(i,2),16)),A=f(a),B=f(b);return`rgb(${A.map((v,i)=>Math.round(lerp(v,B[i],cl(p)))).join(',')})`};
const alpha=(c,a)=>{const v=[1,3,5].map(i=>parseInt(c.substr(i,2),16));return`rgba(${v.join(',')},${a})`};
function rr(g,X,Y,w,h,r){g.beginPath();g.roundRect(X,Y,Math.max(0,w),Math.max(0,h),Math.min(r,Math.max(0,w)/2,Math.max(0,h)/2))}
function mw(s,f,ls=0){x.save();x.font=f;x.letterSpacing=ls+'px';const w=x.measureText(s).width;x.restore();return w}
// Texto cinético: cada letra chega de um lugar diferente e assenta
const _lay={};
function lay(s,f,ls){const k=s+f+ls;if(_lay[k])return _lay[k];x.save();x.font=f;x.letterSpacing=ls+'px';const r=[];for(let i=0;i<s.length;i++)r.push(x.measureText(s.slice(0,i)).width);r.w=x.measureText(s).width-ls;x.restore();return _lay[k]=r}
function T(t,s,X,Y,size,o={}){
 const f=`${size}px ${o.f||'Titulo'}`,ls=(o.ls??-.035)*size,L=lay(s,f,ls),t0=o.t0??-9,st=o.st??.022,du=o.du??.5;
 if(t<t0)return L.w;const ou=o.t1!=null?seg(t,o.t1,o.t1+(o.od??.28)):0;if(ou>=1)return L.w;
 const ax=o.al==='c'?-L.w/2:o.al==='r'?-L.w:0;
 x.save();x.translate(X,Y+(o.oy??-60)*E.i(ou));x.globalAlpha=(o.a??1)*(1-E.io(ou));x.font=f;x.fillStyle=o.c||C.tinta;x.textBaseline='alphabetic';
 const end=t0+st*s.length+du;
 if(t>=end){x.letterSpacing=ls+'px';if(ou>0)x.filter=`blur(${(ou*14).toFixed(1)}px)`;x.fillText(s,ax,0);x.restore();return L.w}
 for(let i=0;i<s.length;i++){if(s[i]===' ')continue;const p=seg(t,t0+i*st,t0+i*st+du);if(p<=0)continue;const e=E.x(p),r=Math.sin(i*12.9898+s.length)*43758.5453,n=(r-Math.floor(r))-.5;
  x.save();x.globalAlpha*=cl(p*2.6);x.translate(ax+L[i]+n*size*.5*(1-e),(1-e)*size*(o.up??.62)*(1+n*.7));x.rotate(n*.5*(1-e));
  const b=(1-e)*size*.11;if(b>.6)x.filter=`blur(${b.toFixed(1)}px)`;x.fillText(s[i],0,0);x.restore()}
 x.restore();return L.w}
function mono(s,X,Y,size,c,a=1,al='left'){x.save();x.globalAlpha*=a;x.font=`${size}px Mono`;x.letterSpacing=(size*.09)+'px';x.textAlign=al;x.fillStyle=c;x.fillText(s,X,Y);x.restore()}
const dotC={};
function pontos(c,a,ox=0,oy=0,mask){ // malha de pontos do site
 const k=c;if(!dotC[k]){const d=document.createElement('canvas');d.width=W+80;d.height=H+80;const g=d.getContext('2d');g.fillStyle=c;for(let j=0;j<d.height;j+=40)for(let i=0;i<d.width;i+=40){g.beginPath();g.arc(i+20,j+20,3,0,7);g.fill()}dotC[k]=d}
 x.save();x.globalAlpha*=a;if(mask){x.beginPath();mask.forEach(m=>x.rect(...m));x.clip()}x.drawImage(dotC[k],((ox%40)+40)%40-40,((oy%40)+40)%40-40);x.restore()}
function papel(t){x.fillStyle=C.papel;x.fillRect(0,0,W,H);const g=x.createRadialGradient(W,H*.94,0,W,H*.94,W*.93);g.addColorStop(0,alpha(C.claro,.30));g.addColorStop(1,alpha(C.claro,0));x.fillStyle=g;x.fillRect(0,0,W,H)}
function fluxo(t,a,b,c){x.fillStyle=a;x.fillRect(0,0,W,H);[[.25+.18*Math.sin(t*.7),.22+.1*Math.cos(t*.9),900,b,.95],[.85+.12*Math.cos(t*.6),.62+.14*Math.sin(t*.8),820,c,.75],[.1+.1*Math.sin(t*.5+2),.95,760,b,.7]].forEach(([u,v,r,k,al])=>{const g=x.createRadialGradient(u*W,v*H,0,u*W,v*H,r);g.addColorStop(0,alpha(k,al));g.addColorStop(1,alpha(k,0));x.fillStyle=g;x.fillRect(0,0,W,H)})}
// ---- transições: cada uma recebe p (0..1) e define a forma por onde a cena nova aparece.
// Crie a da marca a partir da logo dela: é o que mais faz o vídeo parecer "da empresa".
const TRANS={
 degraus:(p,n=6)=>{const h=H/n;for(let i=0;i<n;i++){const q=E.iox(cl(p*1.55-i*.11));if(q>0)x.rect(0,H-(i+1)*h-1,W*q,h+2)}},
 circulo:(p,cx=W/2,cy=H/2,r0=0)=>{x.arc(cx,cy,r0+Math.hypot(W,H)*E.iox(p),0,7)},
 cortina:p=>{const q=E.iox(p);x.roundRect(0,H-H*q,W,H*q+W,(1-q)*W*.45)},
 persiana:(p,n=7)=>{const w=W/n;for(let i=0;i<n;i++){const q=E.iox(cl(p*1.6-i*.1));if(q>0)x.rect(i*w-1,0,w+2,H*q)}},
 // caminho SVG da logo que cresce até cobrir a tela. 'dentro' = um ponto que cai na parte cheia dela
 logo:(p,d,vb,dentro=[vb[0]/2,vb[1]/2],giro=0)=>{const k=Math.exp(lerp(Math.log(.02*W/vb[0]),Math.log(60*W/vb[0]),E.io(p))),m=new DOMMatrix().translate(W/2,H/2).rotate(giro*(1-p)).scale(k).translate(-dentro[0],-dentro[1]),q=new Path2D();q.addPath(new Path2D(d),m);return q}};
function mascara(p,tipo,fn,...a){if(p<=0)return;if(p>=1)return fn();x.save();x.beginPath();const q=TRANS[tipo](p,...a);q?x.clip(q):x.clip();fn();x.restore()}
// logo em vetor: d = caminho(s) SVG, vb = [largura, altura] do viewBox, larg em px
function logoSVG(d,vb,X,Y,larg,c,a=1){x.save();x.globalAlpha*=a;x.translate(X,Y);x.scale(larg/vb[0],larg/vb[0]);x.fillStyle=c;(Array.isArray(d)?d:[d]).forEach(p=>x.fill(new Path2D(p),'evenodd'));x.restore()}
function cursor(X,Y,s=1,c=C.tinta){x.save();x.translate(X,Y);x.scale(s*1.7,s*1.7);x.beginPath();x.moveTo(0,0);x.lineTo(0,34);x.lineTo(8.5,26.5);x.lineTo(14,39);x.lineTo(20,36.4);x.lineTo(14.6,24.2);x.lineTo(25.5,24.2);x.closePath();x.shadowColor='rgba(0,0,0,.35)';x.shadowBlur=14;x.shadowOffsetY=5;x.fillStyle=c;x.fill();x.shadowColor='transparent';x.lineWidth=2.4;x.strokeStyle='#fff';x.stroke();x.restore()}
function toque(X,Y,p,c){if(p<=0||p>=1)return;x.save();x.beginPath();x.arc(X,Y,30+130*E.o(p),0,7);x.strokeStyle=alpha(c,.8*(1-p));x.lineWidth=6*(1-p)+1;x.stroke();x.restore()}
function sombra(b,y,a){x.shadowColor=alpha(C.noite,a);x.shadowBlur=b;x.shadowOffsetY=y}
function check(X,Y,r,p,bg,fg,g=x){if(p<=0)return;const s=E.b(cl(p));g.save();g.translate(X,Y);g.scale(s,s);g.beginPath();g.arc(0,0,r,0,7);g.fillStyle=bg;g.fill();g.beginPath();g.moveTo(-r*.42,r*.02);g.lineTo(-r*.1,r*.34);g.lineTo(r*.44,-r*.3);g.strokeStyle=fg;g.lineWidth=r*.2;g.lineCap=g.lineJoin='round';g.stroke();g.restore()}
// Traço que se desenha até a fração p. Devolve a ponta, para pôr um brilho nela
function linha(pts,p,c,w){let L=0,s=[];for(let i=1;i<pts.length;i++){const d=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]);s.push(d);L+=d}let r=L*cl(p);x.beginPath();x.moveTo(...pts[0]);let e=pts[0];for(let i=0;i<s.length&&r>0;i++){const f=Math.min(1,r/s[i]);e=[lerp(pts[i][0],pts[i+1][0],f),lerp(pts[i][1],pts[i+1][1],f)];x.lineTo(...e);r-=s[i]}x.strokeStyle=c;x.lineWidth=w;x.lineCap=x.lineJoin='round';x.stroke();return e}
// Lista que gira e para num item (dias, meses, serviços). pos = índice atual, pode ser fracionário
function seletor(itens,pos,X,Y,tam,passo,cor,al='center',a=1){x.save();x.textAlign=al;itens.forEach((s,i)=>{const o=i-pos,on=1-cl(Math.abs(o)),v=lerp(cl(.42-Math.abs(o)*.1),1,on)*a;if(v<=0)return;x.globalAlpha=v;x.font=`${tam}px ${on>.5?'Forte':'Titulo'}`;x.letterSpacing=(-tam*.035)+'px';x.fillStyle=cor;x.fillText(s,X,Y+o*passo)});x.restore()}
// Raios atrás da logo, desenhados pequenos e borrados para não ficarem com cara de clip-art
const _ra=document.createElement('canvas');_ra.width=W/4;_ra.height=H/4;
function raios(t,cx,cy,a,c){const g=_ra.getContext('2d'),X=cx/4,Y=cy/4;g.filter='none';g.clearRect(0,0,W/4,H/4);g.filter='blur(7px)';for(let i=0;i<11;i++){const an=i/11*6.283+t*.09+Math.sin(i*7)*.35,wd=.05+.13*Math.abs(Math.sin(i*3.7)),L=H*.22,k=g.createRadialGradient(X,Y,20,X,Y,L*(.5+.5*Math.abs(Math.sin(i*5.1+t*.4))));k.addColorStop(0,alpha(c,.42*a));k.addColorStop(1,alpha(c,0));g.fillStyle=k;g.beginPath();g.moveTo(X,Y);g.lineTo(X+Math.cos(an-wd)*L,Y+Math.sin(an-wd)*L);g.lineTo(X+Math.cos(an+wd)*L,Y+Math.sin(an+wd)*L);g.fill()}x.save();x.globalCompositeOperation='lighter';x.imageSmoothingQuality='high';x.drawImage(_ra,0,0,W,H);x.restore()}
function botao(s,X,Y,w,h,p,bg,fg,tam){if(p<=0)return;const e=E.s(cl(p));x.save();x.translate(X,Y);x.scale(e,e);sombra(50,18,.35);x.fillStyle=bg;rr(x,-w/2,-h/2,w,h,h/2);x.fill();x.shadowColor='transparent';x.font=`${tam}px Titulo`;x.letterSpacing=(-tam*.03)+'px';x.textAlign='center';x.fillStyle=fg;x.fillText(s,0,tam*.35);x.restore()}
// ---- montagem: cenas em ordem, [{ini, desenha, trans, args, dur}]. A troca acontece em volta de 'ini'
function monta(t,cenas){x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.filter='none';x.shadowColor='transparent';x.globalCompositeOperation='source-over';
 let k=0;for(let i=1;i<cenas.length;i++)if(t>=cenas[i].ini-(cenas[i].dur??.62)*.55)k=i;
 const c=cenas[k],d=c.dur??.62,p=k?(t-c.ini+d*.55)/d:1;if(p>=1||!c.trans)return c.desenha(t);cenas[k-1].desenha(t);mascara(p,c.trans,()=>c.desenha(t),...(c.args||[]))}

'use strict';
// Exemplo que roda: cinco cenas curtas com as peças do kit. Apague e escreva as da sua marca.
// A.nome = segundo em que a palavra é dita (tempos.json). MARCA = marca.json. C = cores.
let noite,cel,mesa,placas,lg=MARCA.logo;
async function prepara(){
 noite=palco();cel=celular();noite.add(cel.obj);
 mesa=estudio({y:-2.4});placas=[
  placa(g=>{g.fillStyle=C.marca;g.fillRect(0,0,1200,1200);[C.vivo,C.claro,C.papel,C.tinta].forEach((c,i)=>{g.fillStyle=c;g.beginPath();g.roundRect(110+i%2*510,110+(i>>1)*510,470,470,60);g.fill()})},C.marca),
  placa(g=>{g.fillStyle=C.papel;g.fillRect(0,0,1200,1200);g.fillStyle=C.tinta;g.font='760px Forte';g.textAlign='center';g.fillText('Aa',600,860)},'#ffffff'),
  placa(g=>{g.fillStyle=C.vivo;g.fillRect(0,0,1200,1200);g.translate(250,250);g.scale(7,7);g.fillStyle=C.tinta;g.fill(new Path2D(lg.d))},C.vivo)];
 placas.forEach(p=>mesa.add(p.obj))}
// 1. a semana gira junto com a fala na tela do celular e a câmera recua até mostrar que é um celular
function cSemana(t){const g=cel.g,pos=E.iox(seg(t,A.terca-.2,A.terca+.2))+E.iox(seg(t,A.quarta-.2,A.quarta+.2)),z=E.iox(seg(t,A.parada-.75,A.parada+.15));
 g.fillStyle=C.fundo;g.fillRect(0,0,1100,2373);const dias=['segunda','terça','quarta','quinta','sexta','sábado','domingo','segunda','terça','quarta'];
 dias.forEach((d,i)=>{const o=i-pos,on=1-cl(Math.abs(o));g.globalAlpha=lerp(cl(.42-Math.abs(o)*.1),1,on);g.font=`170px ${on>.5?'Forte':'Titulo'}`;g.textAlign='center';g.fillStyle=on>.5?C.vivo:C.papel;g.fillText(d,550,1200+o*215)});g.globalAlpha=1;cel.atualiza();
 cel.obj.position.set(0,1.56,0);cel.obj.rotation.set(0,-.35*z,0);x.fillStyle=C.noite;x.fillRect(0,0,W,H);
 T(t,'a sua marca ali,',84,300,84,{f:'Texto',c:C.claro,t0:A.parada-.55});T(t,'parada.',76,490,190,{f:'Forte',c:C.papel,t0:A.parada-.1});
 mira([0,lerp(1.6,2.5,z),lerp(4.45,10.6,z)],[0,lerp(1.6,1.95,z),0]);render(noite)}
// 2. texto puro sobre papel
function cNinguem(t){papel(t);pontos(C.claro,.8,t*8,-t*5);T(t,'Ninguém vê',84,820,130,{f:'Titulo',c:C.cinza,t0:A.ninguem-.05});T(t,'o que não',84,960,130,{f:'Titulo',c:C.cinza,t0:A.ninguem+.45});T(t,'se mexe.',76,1160,220,{f:'Forte',t0:A.mexe-.3})}
// 3. cor, letra e logo viram camadas e se encaixam
function cCamadas(t){papel(t);const e=E.iox(seg(t,A.encaixa-.1,A.encaixa+.5)),m=[A.cor,A.letra,A.logo],act=t<A.letra-.1?0:t<A.logo-.1?1:2;
 T(t,'A Marcena pega',84,300,88,{f:'Texto',c:C.cinza,t0:A.marca-.1,t1:A.encaixa-.3});
 const pos=E.iox(seg(t,m[1]-.3,m[1]+.1))+E.iox(seg(t,m[2]-.3,m[2]+.1)),a=seg(t,m[0]-.3,m[0])*(1-seg(t,A.encaixa-.3,A.encaixa-.05));x.save();x.beginPath();x.rect(0,350,W,250);x.clip();seletor(['a sua cor','a sua letra','a sua logo'],pos,84,530,150,200,C.tinta,'left',a);x.restore();
 T(t,'e encaixa tudo',84,300,88,{f:'Texto',c:C.cinza,t0:A.encaixa-.05});T(t,'num filme só.',80,470,140,{f:'Forte',c:C.marca,t0:A.so-.45});
 rig({az:.785+.1*Math.sin(t*.8),el:.6,px:185,oy:290});placas.forEach((p,i)=>{const s=E.s(seg(t,m[i]-.3,m[i]+.6));p.obj.visible=s>0;p.obj.position.y=lerp((1-i)*1.75,(1-i)*.21,e)+(1-s)*3;p.opacidade(lerp(i<act?.14:1,1,e))});
 render(mesa)}
// 4. assinatura
function cFim(t){fluxo(t,C.fundo,C.marca,C.noite);raios(t,W/2,720,E.o(seg(t,A.marca2,A.marca2+.8)),C.vivo);
 const s=E.s(seg(t,A.marca2-.05,A.marca2+.7));x.save();x.translate(W/2,720);x.scale(s,s);logoSVG(lg.d,lg.vb,-150,-150,300,C.vivo);x.restore();
 T(t,MARCA.nome,W/2,1080,190,{f:'Forte',al:'c',c:C.papel,t0:A.marca2+.05});T(t,MARCA.slogan,W/2,1200,64,{f:'Texto',al:'c',c:C.claro,t0:A.marca2+.75});
 botao(MARCA.site,W/2,1420,700,136,seg(t,A.cena+.3,A.cena+1),C.papel,C.tinta,56)}
const CENAS=[{ini:0,desenha:cSemana},{ini:A.ninguem-.1,desenha:cNinguem,trans:'persiana'},{ini:A.marca-.2,desenha:cCamadas,trans:'degraus'},{ini:A.marca2-.25,desenha:cFim,trans:'logo',args:[lg.d,lg.vb,lg.dentro],dur:.8}];

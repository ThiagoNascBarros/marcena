# Ofício: como as cenas funcionam

Cada cena é uma função `desenha(t)`, com `t` em segundos. O mesmo `t` tem de dar sempre o mesmo quadro: nada de `Math.random()`, `Date` ou estado que se acumula, porque os quadros são feitos em paralelo e fora de ordem. Para "acaso", use `Math.sin(i*12.9898)*43758.5453` e pegue a parte decimal. Física: calcule antes e grave (veja `queda.cjs`).

`cenas.js` define `async function prepara()` (cria cenas 3D e carrega imagens) e `const CENAS=[{ini,desenha,trans,args,dur}]`. A troca acontece em volta de `ini`; sem `trans`, é corte seco.

## 2D (`nucleo.js`; contexto em `x`, tela `W` x `H`)

- Tempo: `seg(t,a,b)` dá 0..1 entre dois instantes. Curvas em `E`: `o` e `x` para chegar, `i` e `ix` para sair, `io` e `iox` para atravessar, `s` para mola, `b` para passar do ponto e voltar.
- `T(t,texto,x,y,tamanho,{f,c,al,t0,t1,ls,st,du})`: letras que chegam uma a uma e saem borradas. É uma entrada entre muitas: varie com máscara, corte, escala, digitação, letra que vira objeto.
- `seletor`, `linha` (devolve a ponta), `logoSVG`, `botao`, `cursor`, `toque`, `check`, `mono`, `raios`, `pontos`, `papel`, `fluxo`, `sombra`, `mix`, `alpha`.
- `mascara(p,tipo,fn)` com `TRANS`: `degraus`, `circulo`, `cortina`, `persiana`, `logo`. Para criar a sua, acrescente uma função que desenha o caminho ou devolve um `Path2D`.
- Desfoque em letra grande é caro: use só enquanto ela se move.

## 3D (`tres.js`, three.js r147)

- Pinte o fundo em 2D e chame `render(cena)`, que compõe por cima. O que vier depois fica na frente. Várias cenas 3D dividem o mesmo renderizador.
- `palco()` é o escuro com chão que some; `estudio()` é o claro só com sombra. `mira()` para câmera livre, `rig({px})` para vista de maquete com tamanho exato em pixels. `proj(x,y,z)` diz onde pôr um texto ou cursor.
- Peças: `celular()` (tela viva em `cel.g`), `placa()`, `cartao()`, `palavraCaindo()`, `volume(caminhoSVG)` para dar volume à logo ou a letras. São atalhos; geometria própria do conceito vale mais.
- Armadilhas do r147: cor de material passa por `col()`, mas `Fog` e `clearColor` recebem a cor sem conversão, senão ficam pretos. Prefira a borda transparente do `palco()` à neblina.
- Branco com muita luz perde a forma: use `chapado()` com um tom por face quando quiser desenho gráfico.
- Para a logo 3D terminar igual à original, leve a câmera de frente e cruze com `logoSVG` posicionado por `proj()`.

Palavra que despenca: `glifos.py filme "texto"`, depois, dentro da pasta, `node $S/queda.cjs texto`. Só para palavras curtas.

## Composição para celular

- Palavra forte entre 120 e 260 px, frase de apoio entre 70 e 110. Menos de 45 px não se lê.
- Mantenha o importante entre y 220 e y 1560: o resto fica sob os botões do aplicativo.
- Alterne claro e escuro, cheio e vazio, perto e longe. Três cenas iguais e a pessoa rola a tela.
- Fontes têm larguras muito diferentes: meça com `mw(texto,'200px Forte',-7)` antes de fixar o tamanho, e deixe 80 px de cada lado.
- O texto aparece uns 0,1 s antes da palavra falada. Nome e site ficam na tela pelo menos 2,5 s.
- Mostre a palavra que importa, não a frase inteira: quem ouve não precisa ler tudo.

## Desempenho

Sem placa de vídeo, um quadro com sombra leva de 0,2 a 0,4 s. Fique de olho no "mais lento" que `folha.py` mostra. Se passar de 1 s, reduza luzes com sombra, tamanho de textura e desfoques.

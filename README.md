# Marcena: vídeos de motion design para marcas com o Claude

Marcena é um plugin para o Claude Code que cria vídeos de motion design a partir do site de uma empresa. Ele estuda a marca, propõe um conceito, escreve o roteiro, grava a narração, anima em 2D e 3D, compõe a trilha e entrega um MP4.

![Filme de exemplo do Marcena: os dias da semana giram na tela de um celular, três placas com cor, letra e logo se encaixam, e a marca aparece](docs/imagens/exemplo.gif)

*O filme de exemplo que acompanha o projeto, renderizado pelos scripts deste repositório.*

## Como pedir

> /marcena:marcena faz um motion de 30 segundos para suaempresa.com.br, sem narração, bem-humorado

Ou só: "cria um vídeo animado para divulgar esta padaria", com o link junto.

## Instalar

O uso depende de autorização do autor: veja [Direitos](#direitos).

Você precisa de Python 3.10+, Node 20+, ffmpeg e Chrome ou Chromium. No Linux, crie um ambiente Python e abra o Claude Code com ele ativado, para que os scripts encontrem as bibliotecas:

```bash
python3 -m venv ~/.marcena/venv
source ~/.marcena/venv/bin/activate
pip install playwright numpy scipy soundfile pillow fonttools brotli faster-whisper
claude
```

Dentro do Claude Code:

```
/plugin marketplace add ThiagoNascBarros/marcena
/plugin install marcena@marcena
```

A narração é opcional e pede mais: git, cmake, ninja, 8 GB de memória e cerca de 3 GB de disco. O Claude instala o motor de voz quando um filme precisar dele.

## O que torna cada filme diferente

- **Conceito antes da cena.** O Claude escreve cinco ideias e corta as que serviriam para qualquer concorrente.
- **Memória do que já foi feito.** O arquivo `~/.marcena/filmes.md` registra o que cada filme usou, para o próximo não repetir.
- **Repertório, não molde.** Estruturas, mundos visuais e transições servem de ponto de partida; quando a ideia pede outra coisa, o Claude escreve do zero.

## Como funciona

| Etapa | O que acontece | Script |
| --- | --- | --- |
| Marca | Captura telas, cores, fontes, logos e textos do site | `marca_site.py` |
| Projeto | Cria a pasta do filme com um exemplo que roda | `novo.py` |
| Voz | Grava a narração e confere palavra por palavra | `voz_grava.sh`, `palavras.py` |
| Sincronia | Liga cada momento da imagem a uma palavra falada | `tempos.py` |
| Revisão | Monta uma folha de quadros antes do render | `folha.py` |
| Trilha | Sintetiza música e efeitos, sem banco de áudio | `som.py` |
| Render | Gera o MP4 em partes paralelas e junta o som | `render.py` |

As cenas são funções do tempo em JavaScript, desenhadas num canvas e capturadas pelo Chrome. Você também pode rodar tudo à mão: o [guia de uso](docs/guia.md) mostra os comandos, os arquivos de um projeto e os problemas comuns.

## Limites

- O render usa o processador, não a placa de vídeo. Cenas 3D com sombra demoram: o exemplo, de 19 segundos a 15 quadros por segundo, levou 5 min 33 s num computador de 8 núcleos.
- O Claude não ouve o áudio: confere a mixagem por transcrição e medição. Ouça antes de publicar.
- Fontes, logos e imagens de um site pertencem à empresa. Peça a aprovação dela antes de divulgar o filme.
- O Marcena não corta nem legenda gravações prontas.

## Feito com

| Parte | Ferramenta | Licença |
| --- | --- | --- |
| 3D | three.js r147 | MIT |
| Física | cannon-es | MIT |
| Voz | ZONOS3-Mini (Zyphra) | MIT, pesos Apache 2.0 |
| Transcrição | faster-whisper | MIT |
| Captura | Playwright | Apache 2.0 |
| Fontes do exemplo | Sora, JetBrains Mono | OFL |

O repositório não inclui nenhuma delas: os scripts e o `pip` baixam cada uma na hora.

## Direitos

Criado e mantido por Thiago do Nascimento Barros.

Código e textos © 2026 Thiago do Nascimento Barros. Todos os direitos reservados: você pode ler o código aqui, mas usar, copiar, modificar ou distribuir exige autorização por escrito. Para pedir, [abra uma issue](https://github.com/ThiagoNascBarros/marcena/issues). Os termos estão em [LICENSE](LICENSE).

Achou um erro ou tem uma ideia? Veja [CONTRIBUTING.md](CONTRIBUTING.md). Falhas de segurança seguem por [SECURITY.md](SECURITY.md).

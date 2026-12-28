# Guia de uso dos scripts

O Claude roda estes comandos por você. Use o guia para rodar à mão, entender um projeto ou corrigir um problema. Antes, prepare o ambiente como no [README](../README.md#instalar).

Na raiz do repositório, com o ambiente Python ativado:

```bash
S=$PWD/skills/marcena/scripts
```

## Ver o exemplo sem narração

Crie o projeto. O comando baixa three.js, cannon-es e as fontes pelo npm:

```bash
python3 $S/novo.py filme
```

Escreva os instantes das cenas, em segundos. Com narração, `tempos.py` gera este arquivo:

```bash
echo '{"voz_inicio":0.35,"seg":0.35,"terca":0.93,"quarta":1.45,"parada":3.72,"ninguem":4.5,"mexe":6.48,"marca":7.47,"cor":8.88,"letra":9.94,"logo":11.2,"encaixa":11.96,"so":13.49,"marca2":14.15,"cena":16.11,"fim":19.28}' > filme/tempos.json
```

Confira os quadros e abra `folha.jpg`:

```bash
python3 $S/folha.py filme 0:19:1 folha.jpg
```

Componha a trilha:

```bash
(cd filme && PYTHONPATH=$S python3 trilha.py)
```

Renderize:

```bash
python3 $S/render.py filme filme.mp4 --som filme/mix.wav
```

Para um teste mais rápido, limite o trecho e a taxa de quadros: `--de 4 --ate 6 --fps 15`.

## Fazer um filme com narração

1. Instale a voz uma vez: `bash $S/voz_instala.sh`. O script usa `ninja`; se ele faltar, instala pelo `pip` com `--break-system-packages`. Para evitar isso, instale antes o pacote do sistema (`ninja-build` no Ubuntu).
2. Escreva `filme/roteiro.txt` e grave três tomadas: `bash $S/voz_grava.sh filme/roteiro.txt voz Leonor 1 2 3`.
3. Transcreva e compare com o roteiro: `python3 $S/palavras.py filme/roteiro.txt voz/*.wav`. Cada áudio ganha um `.json` com o tempo das palavras.
4. Ligue as cenas às palavras em `filme/marcos.json` e rode `python3 $S/tempos.py filme voz/Leonor-1.json`.
5. Passe o caminho completo da tomada à trilha: `(cd filme && PYTHONPATH=$S python3 trilha.py "$OLDPWD/voz/Leonor-1.wav")`.
6. Confira a folha de quadros e renderize, como no exemplo.

## Arquivos de um projeto

| Arquivo | Para que serve | Quem escreve |
| --- | --- | --- |
| `marca.json` | Nome, cores, logo, fontes e formato | Você |
| `roteiro.txt` | Texto da narração | Você |
| `marcos.json` | Palavra que dispara cada momento | Você |
| `tempos.json` | Instante de cada momento, em segundos | `tempos.py`, ou você sem narração |
| `cenas.js` | Cenas, cada uma uma função do tempo | Você |
| `trilha.py` | Música e efeitos | Você |
| `nucleo.js`, `tres.js` | Peças prontas em 2D e 3D | Kit |
| `projeto.js` | Marca e tempos reunidos para o navegador | Gerado; não edite |

O formato padrão é 1080 x 1920. Para outro, mude `largura` e `altura` em `marca.json` e ajuste as cenas.

## Todos os scripts

| Script | Uso |
| --- | --- |
| `marca_site.py` | `marca_site.py https://site.com PASTA_SAIDA [--idioma pt-BR]` |
| `novo.py` | `novo.py PASTA` |
| `fontes.py` | `fontes.py fonte.woff2 PASTA Titulo=620 Forte=780 Texto=500` |
| `voz_instala.sh` | `voz_instala.sh [pasta] [idioma]` |
| `voz_grava.sh` | `voz_grava.sh roteiro.txt PASTA_SAIDA Voz 1 2 3` |
| `palavras.py` | `palavras.py roteiro.txt a.wav [b.wav ...]` |
| `tempos.py` | `tempos.py PASTA voz.json` |
| `folha.py` | `folha.py PASTA 0:12:0.8 saida.jpg [colunas] [largura]` |
| `render.py` | `render.py PASTA saida.mp4 [--fps 60] [--partes N] [--som mix.wav] [--de 0 --ate 5]` |
| `glifos.py` | `glifos.py PASTA "texto"`: contorno das letras para o 3D |
| `queda.cjs` | `node queda.cjs texto`, dentro do projeto: física da palavra que despenca |

`som.py` e `comum.py` são bibliotecas dos outros scripts.

## Problemas comuns

| Mensagem ou sintoma | O que fazer |
| --- | --- |
| `externally-managed-environment` no `pip` | Crie e ative o ambiente Python, como no README. |
| `ModuleNotFoundError: No module named 'som'` | Rode a trilha com `PYTHONPATH=$S`, com `S` em caminho completo. |
| `Fonte não encontrada` | Rode `fontes.py` ou corrija os caminhos em `marca.json`. |
| `Falta 'fim' em tempos.json` | Acrescente `"fim"` ou passe `--ate`. |
| `Não achei na fala` | A transcrição escreveu a palavra de outro jeito: veja o `.json` do áudio e ajuste `marcos.json`. |
| Gravação cai com código 137 | Faltou memória. Não grave e transcreva ao mesmo tempo. |
| Render lento | Reduza sombras, desfoques e texturas grandes. `folha.py` mostra o quadro mais lento. |

## Ir além

- [Ideias](../skills/marcena/references/ideias.md): portas para o conceito, estruturas, mundos visuais e transições.
- [Ofício](../skills/marcena/references/oficio.md): como escrever cenas em 2D e 3D.
- [Som e voz](../skills/marcena/references/som-e-voz.md): narração, trilha e mixagem.

# Voz e som

## Narração

Motor padrão: ZONOS3-Mini, aberto, roda em CPU.

1. `bash $S/voz_instala.sh` uma vez, em segundo plano (uns 10 minutos, 3 GB).
2. `bash $S/voz_grava.sh roteiro.txt voz Leonor 1 2 3`: cada número é uma tomada diferente do texto inteiro. Cerca de 2 minutos por tomada de 45 s.
3. `python3 $S/palavras.py roteiro.txt voz/*.wav`: escolha uma tomada sem diferenças que importem.

- Grave tudo de uma vez. Frases gravadas separadas soam picotadas.
- O que muda a fala é a pontuação. Vírgula respira, ponto para, dois-pontos cria expectativa, exclamação levanta o final. Escreva número e sigla por extenso.
- `TEMPO=0` acalma, `TEMPO=2` acelera. Os outros controles estão dentro do script.
- Não rode a transcrição e a gravação juntas em máquina com 8 GB: o processo morre com código 137.
- Vozes em português: Leonor (mulher) e Thiago (homem). A masculina teve alguns sons com cara de Portugal em teste; mande uma amostra antes de usar em marca brasileira.
- A pessoa pode mandar a própria gravação, ou a de alguém que autorizou. Funciona igual e costuma ser melhor.
- Com mais de um filme no mesmo perfil, varie voz, ritmo ou formato.

## Trilha (`som.py`)

Tudo é sintetizado, então não há licença de música para resolver. Abra o arquivo: cada efeito tem um comentário dizendo a que imagem pertence.

- `ancora` do `Filme` cai no momento mais importante, para o compasso começar junto com ele.
- `clima`, `contido`, `cresce`, `groove`, `revela`, `final` cobrem um arco comum. Para outro arco, monte com os instrumentos ou escreva novos: percussão com o som do ofício, uma nota só, nenhuma música.
- Escolha `ACORDES` e bpm diferentes dos do filme anterior, ou escreva uma progressão.
- Todo movimento visível tem som, mas em volumes diferentes: um protagonista por vez.
- Passe em `nome=[(inicio,fim)]` os trechos em que a voz fala o nome da empresa. Música e efeitos abaixam ali.

`mixa` imprime os níveis: a voz deve ficar 5 dB ou mais acima da música, e o filme sai em -14 LUFS, o padrão das redes.

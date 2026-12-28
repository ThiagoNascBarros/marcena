#!/bin/bash
# Grava a narração inteira de uma vez (sem cortar em frases, para não soar picotada), uma tomada por semente.
# uso: voz_grava.sh roteiro.txt PASTA_SAIDA Voz 1 2 3     ex.: voz_grava.sh roteiro.txt voz Leonor 1 2
# Ritmo: TEMPO=1 (0 = calmo, 2 = rápido). Motor em MARCENA_ZONOS, padrão ~/.marcena/zonos
T="$(cat "$1")"; O=$(realpath -m "$2"); V=$3; shift 3; mkdir -p "$O"; cd "${MARCENA_ZONOS:-$HOME/.marcena/zonos}/servers/ggml" || exit 1
E=$(find gguf/voices -name "$V*embedding.npy" | head -1); [ -n "$E" ] || { echo "Voz $V não encontrada:"; find gguf/voices -name '*embedding.npy'; exit 1; }
for s in "$@"; do ./build/zonos3-cli gguf/backbone-ptq.gguf --zac gguf/zac.gguf --tts "$T" "$O/$V-$s.wav" --max 2600 --fmax 19900 --speaker-embedding "$E" --seed "$s" \
 --control delivery.conversational=4 --control expressive.expressive=8 --control pitch.pitch_range=1.5 --control texture.husky=1.5 --control room.clean=3 --control delivery.tempo="${TEMPO:-1}" >"$O/$V-$s.log" 2>&1 \
 && echo "$O/$V-$s.wav $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$O/$V-$s.wav")s" || { echo "falhou $V-$s (código $?; 137 = faltou memória)"; tail -2 "$O/$V-$s.log"; }; done

#!/bin/bash
# Compila o ZONOS3-Mini (MIT; pesos Apache 2.0) em CPU e baixa as vozes. Leva uns 10 minutos na primeira vez: rode em segundo plano.
# uso: voz_instala.sh [pasta=~/.marcena/zonos] [idioma=Portuguese]
set -e; D=${1:-$HOME/.marcena/zonos}; I=${2:-Portuguese}; H=https://huggingface.co/Zyphra/ZONOS3-Mini/resolve/main
[ -d "$D" ] || git clone -q --depth 1 --recurse-submodules https://github.com/Zyphra/ZONOS3-Mini "$D"
cd "$D/servers/ggml"; command -v ninja >/dev/null || pip install -q --break-system-packages ninja
[ -x build/zonos3-cli ] || { cmake -B build -G Ninja -DCMAKE_BUILD_TYPE=Release >cmake.log 2>&1; cmake --build build -j"$(nproc)" >>cmake.log 2>&1 || { tail -20 cmake.log; exit 1; }; }
mkdir -p "gguf/voices/$I"
for f in backbone-ptq.gguf zac.gguf steer.gguf; do [ -s gguf/$f ] || { curl -fsSL -o gguf/$f.parte "$H/gguf/$f" && mv gguf/$f.parte gguf/$f; }; done
for v in $(curl -fsSL "https://huggingface.co/api/models/Zyphra/ZONOS3-Mini/tree/main/gguf/voices/$I" | python3 -c "import json,sys;print(*[x['path'].split('/')[-1] for x in json.load(sys.stdin) if x['path'].endswith('embedding.npy')])"); do [ -s "gguf/voices/$I/$v" ] || curl -fsSL -o "gguf/voices/$I/$v" "$H/gguf/voices/$I/$v"; done
echo "Voz pronta em $D. Vozes: $(ls gguf/voices/$I | sed 's/.embedding.npy//' | tr '\n' ' ')"

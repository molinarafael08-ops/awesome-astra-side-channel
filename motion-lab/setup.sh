#!/bin/sh
# Run from motion-lab for noncommercial research. Model terms:
# https://huggingface.co/eschmechel/auto-avsr-lrs3-vsr-int8-onnx
set -eu
mkdir -p assets
cd assets
base=https://huggingface.co/eschmechel/auto-avsr-lrs3-vsr-int8-onnx/resolve/main
curl -fLS "$base/lipread_ctc.int8.onnx" -o model.onnx
curl -fLS "$base/tokens.json" -o tokens.json
sha256sum -c <<'CHECK'
da02d72ee472eb3d7d50f7dd309bfe81973acb4cac8bb770dd86aa97872f195b  model.onnx
97f0f20cfebadaf51f7cdb9e7a26835fa0fbd6a956701434e899a4f9934d979c  tokens.json
CHECK
split -b 8388608 -d assets/model.onnx assets/part-
curl -fsSL https://registry.npmjs.org/onnxruntime-web/-/onnxruntime-web-1.22.0.tgz | tar xz --strip-components=2 package/dist/ort.wasm.min.js package/dist/ort-wasm-simd-threaded.wasm package/dist/ort-wasm-simd-threaded.mjs
echo 'Ready. Run python3 -m http.server 3000 from motion-lab.'

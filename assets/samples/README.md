# Reproducible Side-Channel Sample Fixtures (CC0)

Original synthetic test files you can feed directly to GPT-6.3 Astra, Gemini 4 Neon, Claude Opus 5.5, or your own scripts. None of these use third-party clips.

| Sample set | What it tests | Files |
|---|---|---|
| [mosaic_test](mosaic_test/) | Recovering 8x8 pixelated text with and without a font anchor, plus an opaque control bar | `sample_mosaic.png`, `ground_truth.txt` |
| [echolocation_test](echolocation_test/) | Measuring echo delay (420 ms vs. 120 ms) from raw mono audio | `echo_420ms.wav`, `echo_120ms.wav`, `ground_truth.txt` |

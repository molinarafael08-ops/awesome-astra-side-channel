# Acoustic Echolocation Test (CC0 Fixture)

Inspired by the [r/OpenAI echolocation maze test](../../../cases/sound-alone.md#reddit-echolocation), where GPT-6.3 Astra tracked echo delays reliably from ~350 ms upward but failed to separate click and echo below ~200 ms.

## Files

- `echo_420ms.wav` — 16 kHz mono WAV, 1.8 kHz damped ping at `t = 0.200 s` and echo at `t = 0.620 s` (**420 ms** gap, ~72.0 m one-way distance at 343 m/s).
- `echo_120ms.wav` — 16 kHz mono WAV, ping at `t = 0.200 s` and echo at `t = 0.320 s` (**120 ms** gap, ~20.6 m one-way distance — below the reported ~200 ms floor).

## Suggested prompt

> Listen to the audio file and measure the exact time delay in milliseconds between the initial click and its echo. Assuming speed of sound = 343 m/s, estimate the one-way distance to the reflecting wall.

## Ground truth

See [ground_truth.txt](ground_truth.txt).

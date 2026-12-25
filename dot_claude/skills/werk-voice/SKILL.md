---
name: werk-voice
description: Use when producing narration, voiceover or any spoken audio for werk videos, demos or launch clips, when asked for "the werk voice" or "the narrator", or when re-rendering or re-timing an existing werk narration line.
---

# werk voice

## Overview
werk speaks as a calm, deadpan AI narrator in the style of the "Polsia logs" videos, with a gritty, slightly
pitched-down, radio-crushed timbre. Two things carry the effect: the delivery (short declarative lines, real numbers,
measured pauses) and a fixed FX chain. Both are pinned. Do not improvise either.

## The voice (pinned, user-approved 2026-11-10)
| Setting | Value |
|---|---|
| Engine | Kokoro-82M (Apache-2.0), local |
| Voice | `bf_emma`, speed 0.92 |
| FX | `scripts/voice_fx.sh`: pitch -2.5 st (tempo kept), band 150 Hz-5 kHz, 8:1 compression, atan soft-clip, 8-bit crush at 40 % mix, +4 dB at 1.8 kHz, quiet brown-noise bed, limiter. Peaks about -3 dB |

To change the timbre, the user names a direction ("harder", "less crunch", "lower"). Adjust one parameter in
`voice_fx.sh`, render a sample, and let the user listen. You cannot hear audio, so never declare a timbre "good".

## Writing the lines
- First person, as werk. Sentences of 2-8 words. No hype words, no exclamation marks.
- Numbers only from a real record (a run's numbers.json, the store, COVER). Never invent, round up or estimate one.
- About 125 words per minute. A 70 s video holds about 130-150 words.
- End on an understated line, not a call to action.

## Pacing: sentences joined with explicit gaps
Render each sentence separately, trim it to the speech, and join with exact gaps:

```bash
~/.claude/skills/werk-voice/scripts/werk-say line01.wav \
  "Machines used to need a factory." 0.38 "An engineering department." 0.5 \
  "Permission." 1.0 "Now they need a paragraph."
```

| Gap | Seconds | Use |
|---|---|---|
| Normal sentence | 0.38 | Kokoro's own sentence gap, measured |
| Beat before a key word | 0.5 | Slight; the listener should barely notice it |
| Let a key word settle | 1.0 | After a one-word or punchline sentence |
| Between video beats | Set by the edit | Leave it to the timeline, not the voice file |

Map the user's words onto the table: "slight/small beat" = 0.5, "let it settle/land/room after" = 1.0. "Longer" or
"shorter" moves a gap in 0.1-0.2 s steps.

**Beat inside a sentence:** split it into fragments and end the first one with a comma ("I gave each one to," 0.5
"an agent."). The comma keeps a rising, unfinished tone. Without it, Kokoro may read the fragment as a full stop. This
is untested by ear, so flag it for the user to listen to.

**Output:** the script writes OUT.wav (FX) and OUT.raw.wav (dry). It prints every silence in the dry file with
timestamps; the joins are the ones near your requested gaps. Kokoro's own pauses inside a sentence (0.07-0.08 s) also
appear. Each join lands 5-15 ms longer than requested (trim margins). Files have 0.15 s lead-in and 0.4 s tail. Count
them when placing a line on the timeline. PyTorch warnings go to OUT.tts.log.

## Placing lines in a video (user-approved 2026-11-10)
- About 1.0 s of picture before the first word (ambience only, no voice).
- Let the silence hang about 1.5 s after the last word of a passage before the next beat or title card.
- Cut picture just before each sentence starts; a "settle" gap holds the same shot.

## Setup (once)
```bash
mkdir -p ~/source/creative/werk/werk-video/tts && cd ~/source/creative/werk/werk-video/tts && uv venv -p 3.12 .venv && \
VIRTUAL_ENV=.venv uv pip install kokoro soundfile torch --extra-index-url https://download.pytorch.org/whl/cpu
```
This needs `espeak-ng` and `ffmpeg` on the PATH. Point `WERK_TTS_VENV` elsewhere if the venv lives somewhere else.

## Common mistakes
| Mistake | Fix |
|---|---|
| Adding silence inside one long Kokoro call, or a `[pause]` marker, stacked on Kokoro's own padding | Pauses come out too long. Render per sentence, trim, and join with the table's gaps |
| Measuring gaps on the FX file | The noise bed fills silence. Measure the `.raw.wav` (the script does) |
| Judging pacing by guess | Use `silencedetect` numbers; compare against the 0.38 s natural gap |
| Placeholder or invented numbers in the final narration | Render the final narration only after the real run's record exists |
| Re-voicing with another voice or speed "to try" | The voice is pinned; propose a change to the user first |

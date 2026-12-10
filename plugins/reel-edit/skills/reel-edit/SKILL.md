---
name: reel-edit
description: Edit raw talking-head or screen-demo footage into a finished Instagram Reel or TikTok that looks edited by a person, not by AI. Cuts pauses and fillers, keeps the hook in the first frame, puts screenshots or screen clips where the words name them, adds simple captions and gets the voice to the right loudness. Use whenever someone sends raw footage and wants it edited, cut, tightened or captioned for Reels, TikTok or Shorts.
---

# Reel edit

Turns raw clips (a phone talking head, screen recordings, screenshots) into a 1080×1920 video that's ready to post. The bar is a clean edit a person could have made in CapCut or Instagram Edits. When everything is too perfect and too busy, it reads as AI.

## Rules that keep people watching

- **The hook is the first frame.** The first frame already has the person mid-sentence, with nothing before it ("so", "hey", a logo).
- **One idea per video**, usually 15–40 seconds.
- **Something changes every 1–3 seconds,** always because of a word: a new screenshot when the words name a thing, a cut, or a cutaway. Never change things on a timer.
- **Show what's being said.** When the words name a tool, site, repo or result, put that exact thing on screen while it's said. Use real screenshots and real screen recordings, never mock-ups.
- **Never zoom in on a face or flip the footage** unless the user asks. Keep the person at the framing they filmed.
- **Keep it simple:** hard cuts, no tilted stickers, no bouncing text and no floating 3D phones.
- **End on the payoff,** then one short ask, such as a keyword to comment. If the footage has no ending, say so; never invent spoken words.

## Layout

- Overlays (screenshots, numbers) sit in the top third, above the person's head and clear of the top ~250px, which the app's UI covers. Hard cut on, hard cut off. Add a link above a screenshot when the words mention somewhere viewers can go.
- Captions go in the middle-to-lower area, clear of the bottom ~450px and the buttons down the right.
- Default captions are plain white sentence-case text with a thin black outline, a few words at a time, timed to the speech. That's the platform-default look. Use another style only if the user asks.

## Sound

- One continuous voice track under the whole edit.
- Voice chain: `highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=150:makeup=1.5,equalizer=f=4500:t=q:w=1.2:g=2.5,equalizer=f=10000:t=h:w=2000:g=1.5`, then a two-pass `loudnorm=I=-14:TP=-1.5:LRA=7` with the measured values and `linear=true`. Skip heavy noise reduction (`afftdn`), because it makes voices sound muffled.
- If the mic sounds muffled (very little energy above 4 kHz), cut 250–300 Hz by 4–6 dB and lift 2.5–3 kHz by about 6 dB, plus a high shelf near 4.5 kHz. Check the result by measuring each frequency band, not by guessing.
- Only use sound effects or music the user owns or is licensed to use. Never synthesise sound effects.

## Procedure

1. **Check the inputs.** Run ffprobe for resolution, fps and colour, and pull a frame to look at. If the transfer is HLG or PQ (iPhone HDR), convert it to standard video with zscale and tonemap.
2. **Study any reference the user sends before designing anything:** where overlays sit, the caption style, how often things change and what moves.
3. **Transcribe with word timestamps** using faster-whisper `small`, int8 and `word_timestamps=True` (`pip install faster-whisper`). Pass it an audio array rather than a file path.
4. **Plan line by line:** what's on screen for each line, and the caption groups. If the plan reorders anything, show it to the user first.
5. **Make the overlays** as PNGs: real screenshots, or pages rendered with Playwright. Composite them with ffmpeg `overlay=enable='between(t,a,b)'` on word timestamps. Render captions with libass (an .ass file plus `fontsdir`).
6. **Export** as H.264 high profile, crf 17, yuv420p, AAC 256k at 48 kHz, with +faststart and no watermark.
7. **Verify before sending:** loudness about -14 LUFS with peaks at or under -1.5 dB, and a frame sheet (`fps=1,scale=180:-2,tile=7x4`) checked for overlays covering the face, captions clashing with hands, and anything under the app's UI.
8. **Deliver** the video with a one-line summary, and say what the edit couldn't fix: a missing ending, bad lighting or a missing hook.

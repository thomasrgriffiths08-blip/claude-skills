---
name: colour-grade
description: Colour grade video footage (phone clips, talking heads, reels, b-roll) with ffmpeg so it looks clean and consistent instead of flat, orange, grey or washed out. Fixes iPhone HDR footage that blows out when posted, previews five looks on stills before touching the video, then encodes once. Use whenever someone asks to colour grade, colour correct, fix the colours, match clips, or make footage look warmer, cooler, punchier or more cinematic, or says their video looks dull or washed out after uploading.
---

# Colour grade

Grade on stills first, then the video once. Re-encoding a whole clip to try a look wastes minutes, while a still takes a second.

## What you need

- ffmpeg (`ffmpeg -version` to check; on a Mac, `brew install ffmpeg`)
- Python 3
- The script `scripts/grade.py` in this skill's folder

## Steps

1. **Check the clip.** Run `python3 scripts/grade.py probe CLIP`. It prints the size, frame rate and whether the clip is HDR. iPhones record HDR by default, and HDR clips posted as normal video look blown out or grey. The script converts them to normal (SDR) video first. If it warns that it can't, tell the user to turn off HDR Video in the iPhone's camera settings for future clips, then grade anyway.

2. **Preview the looks.** Run `python3 scripts/grade.py preview CLIP --out previews`. This saves a contact sheet (`previews/sheet.jpg`) with three moments from the clip, from left to right: the original, natural, warm, cool, punchy and film. Open the sheet and look at it before recommending anything. Check faces first: skin should look like skin, not orange or grey.
   - **natural:** a light clean-up and the safe default for real footage
   - **warm:** golden and friendly, good for indoor talking heads under cool light
   - **cool:** crisp and clean, good for tech and screen-heavy videos
   - **punchy:** more contrast and colour, good for product and b-roll shots
   - **film:** lifted blacks with soft teal shadows and warm highlights, good for moody or cinematic pieces

3. **Tune it if needed.** `--strength` (0.0–1.0, default 0.7) sets how much of the look is mixed in. Re-run the preview with `--looks natural,warm --strength 0.5` to compare just two at a gentler strength.

4. **Apply once.** Run `python3 scripts/grade.py apply CLIP --look natural --strength 0.7 -o CLIP_graded.mp4`. The output is H.264 video tagged as standard colour, with the original audio copied untouched. The script refuses to overwrite the original file.

5. **For several clips in one video,** give every clip the same look and strength so they match. If one clip is much darker than the rest, run natural on it first and compare the stills side by side.

## Taste

- **Subtle wins.** If a viewer notices the grade, it's too strong, and real footage should still look real. Start at 0.5–0.7.
- **Protect skin.** If a face goes orange or grey, lower the strength or switch to natural.
- **Grade camera footage, not screen recordings.** Grade each camera clip before it goes into a split screen or edit, and leave screen recordings as they are.
- **Show the user the sheet** with a one-line recommendation and why, then apply only the look they pick.

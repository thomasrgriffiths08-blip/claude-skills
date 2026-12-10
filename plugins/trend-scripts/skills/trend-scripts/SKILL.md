---
name: "trend-scripts"
description: "Timed short-form video scripts (Reels, TikTok, Shorts) built on what's trending: researches recent outlier videos, picks a proven format, then writes word-for-word lines with on-screen text, pacing, ending and caption. Use for any request to script or film a video."
---

# Trend scripts

A script that rides a format people are already watching beats a clever script nobody's hungry for. Research first, then write.

## 1. Brief

Get these, asking only for what's missing:
- the idea or topic
- who it's for
- what viewers should do at the end: a keyword, a link, a follow, or nothing
- the footage the user has
- the target length, usually 20–40 seconds

## 2. Research, in about 10 minutes

1. **What's trending:** run `yt-dlp --flat-playlist --dump-json "ytsearchdate50:TOPIC shorts"` for 3–4 angles, and web search the topic for this week's news, which gives a timely hook.
2. **Proof:** find 3–5 outliers, meaning videos with 3x or more their channel's median views. Pull their words with `yt-dlp --write-auto-subs --write-subs --sub-langs "en-orig,en,en-GB,en-US" --sub-format json3 --skip-download -o "%(id)s" URL`, then join `events[].segs[].utf8`.
3. **Structure:** map each outlier beat by beat: the hook, seconds 3–8, the middle, the payoff and the ending.

If you can't run commands, use web search and links the user pastes. Never log into or scrape Instagram.

## 3. Choose the structure

Use the format the proof points to: a list, before and after, build reveal, story or "can X do Y". Copy its structure and pacing, never its words.

## 4. Write

- **0–3 seconds:** the result or the most surprising thing on screen, with 5–8 words of on-screen text and a short first line, all saying the same thing.
- **3–8 seconds:** whatever the hook leaves missing: the proof, why it matters, more context, or the first bit of value.
- **Keep the screen changing:** something new every 2–5 seconds, and the picture always shows what's being said.
- **Link the beats:** join them with "but" and "so", not "and then". Cut any line that could end the video early.
- **Teach something:** include one "This works because..." line giving the real reason.
- **Prove it:** include one proof line with a real number if the user has one, such as what something sold for, views or time saved. Never invent a number; leave a [blank] for the user to fill. Never promise viewers income.
- **End fast:** the payoff, one short ask, then stop. No outro.
- **Pace:** 150–170 words a minute, about 2.5 words a second, so a 30-second script is about 75 words. Mark [pause] before numbers and reveals.
- **Voice:** plain words, short sentences, the user's own way of talking.

## 5. Output, in this order

1. One line giving the idea, the format, and the proof (or "test" if there's none).
2. The script as a table: Time | On screen | Text | Say.
3. Two variant hooks for trial reels.
4. A caption: search words in the first line, then one save or share line, then 3–5 hashtags. Keep any "comment X" ask out of the written caption, because platforms treat it as engagement bait. Say it in the video instead.
5. One honest risk.

If a content-principles skill is installed, follow it too. If the user keeps scripts on a page or in a doc, put the script there.
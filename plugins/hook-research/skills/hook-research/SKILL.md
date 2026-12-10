---
name: "hook-research"
description: "Researched hooks for short-form video: studies the first 3 seconds of outlier videos in the user's niche, finds the patterns that held viewers, and writes 10 ranked hooks (picture, text, first line). Use for hooks, openings, or videos people swipe past."
---

# Hook research

The first 3 seconds decide whether anyone sees the rest. Guessed hooks tend to be vague claims. Researched hooks borrow what already stopped people: the structure, not the words.

## 1. The video

Find out what the video shows (its payoff), who it's for, how it ends (keyword, link or nothing) and what footage exists. If there's a script, read it.

## 2. Collect 15–30 openings that worked

Find outliers on the same kind of subject on YouTube Shorts, TikTok and YouTube. An outlier is a video with 3x or more its channel's median views, and 10x is proof.

```bash
yt-dlp --flat-playlist --dump-json "ytsearchdate50:QUERY shorts" > results.jsonl
yt-dlp --flat-playlist --dump-json --playlist-end 30 "https://www.youtube.com/channel/CHANNEL_ID/shorts" > channel.jsonl
# the first spoken words, from auto-subtitles
yt-dlp --write-auto-subs --write-subs --sub-langs "en-orig,en,en-GB,en-US" --sub-format json3 --skip-download -o "%(id)s" URL
```

In the subtitle file, join `events[].segs[].utf8` and keep the first 15 or so words. The title and thumbnail text often show the on-screen hook.

If you can't run commands, use web search and ask the user to paste links or describe openings that stopped them scrolling. Never log into or scrape Instagram.

## 3. Find the patterns

Sort the openings into types and count them:
- **Result first:** the finished thing is on screen before any words.
- **A specific number or price:** "£1,500", "9 agents".
- **A named thing:** a tool, place, brand or trade.
- **Contrast:** "Everyone thinks X. It's Y."
- **A ranked or escalating list:** "5 skills, each more niche."
- **A callout:** "If you built your site with AI..."

Note what the picture was doing at 0 seconds. Questions are usually the weakest type, and statements with a number or a visible result usually win.

## 4. Write 10 hooks

Each hook has three parts that all say the same thing:
- **The 0.0s picture:** what's on screen, already moving.
- **The text:** 5–8 words in the top third of the frame.
- **The first spoken line:** a statement in plain words, under 15 words.

Use at least four different pattern types, so the hooks are worth testing against each other. Be specific rather than extreme: "£1,500" beats "insane". Never promise viewers income; say what something sold for or what it does.

## 5. Output

Give a table ranked best first:

| # | Pattern | 0s picture | Text | First line | Why it should work (one line, tied to the proof) |

Then pick the top 3 to film as variants for a trial-reel test, and name the proof behind each, or write "test" if there's none. If a content-principles skill is installed, check each hook against its rules.
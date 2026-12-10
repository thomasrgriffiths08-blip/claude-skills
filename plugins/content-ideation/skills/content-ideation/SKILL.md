---
name: "content-ideation"
description: "Short-form video ideas backed by research: finds outlier videos in the user's niche on YouTube Shorts and TikTok, works out why they won, and turns them into a ranked idea bank. Use for any 'what should I post' or 'I've run out of ideas' request."
---

# Content ideation

Most videos fail before they're filmed, because nobody was hungry for the topic. This skill finds proof that a topic and format already pulled an audience, then remakes it for the user's world. It never copies.

## 1. Get the brief

Ask only for what you don't already know:
- the niche, and who the videos are for, in one sentence
- what viewers should do after watching: a product, a community, a service, or nothing yet
- what they can actually film: talking head, screen recordings, builds, b-roll or faceless
- which platforms they post on

## 2. Find outliers

An outlier is a video that got far more views than its channel usually gets. Big views on a big account prove the account, not the idea.
- **What counts:** 3x the channel's median views is a signal, and 10x is proof.
- **Where to look:** prefer channels with 10k–250k followers, and videos from the last 90 days.

If you can run commands, use yt-dlp (`pip install yt-dlp`):

```bash
# newest results for a search
yt-dlp --flat-playlist --dump-json "ytsearchdate50:QUERY shorts" > results.jsonl
# a channel's recent baseline, to work out its median views
yt-dlp --flat-playlist --dump-json --playlist-end 30 "https://www.youtube.com/channel/CHANNEL_ID/shorts" > channel.jsonl
```

1. Run 4–6 different searches: the topic, the problem, the tool, the audience, and a competitor's angle.
2. Work out each candidate's views divided by its channel's median.
3. Keep the top 10–15.

If you can't run commands, use web search (`QUERY site:youtube.com/shorts`, `QUERY tiktok`) and ask the user to paste links to videos that stopped them scrolling. If a vidIQ connector is available, its outlier and trending tools can replace the searches, but not its Instagram tools.

Never log into, browse or scrape Instagram, or use any tool that does, because it can get the user's account restricted. For Instagram examples, ask the user to paste links or send screenshots of their own Insights.

## 3. Work out why each one won

Check these in order, because the answer is usually one of the first two:
1. **Topic:** what problem or desire, and for whom?
2. **Format:** a list, before and after, build reveal, "can X do Y", story, reaction or tutorial.
3. **Hook:** what's on screen at 0 seconds, the text, and the first line.
4. **Delivery and edit.**

Then make sure it wasn't carried by fame, a huge account or a news moment. If the creator posted near-identical copies that flopped, the words weren't what worked.

## 4. Remake, don't copy

Keep the topic and the format, and change the specifics to the user's world, builds and proof. Never translate or reuse another creator's script or footage.

## 5. Output

Give a ranked table, best idea first:

| # | Idea (about 10 words) | Format | Proof (link, views vs the channel's usual) | Why it worked | The user's twist | What they'd film |

Then add:
- the 3 ideas to film first, with one line each on why
- one series idea, a repeatable format people would follow the account for
- "test" next to any idea with no proof behind it

Keep idea lines plain enough for a ten-year-old to get. Every idea must be filmable with what the user has. If a content-principles skill is installed, follow its rules too.
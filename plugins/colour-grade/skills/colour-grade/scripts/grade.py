#!/usr/bin/env python3
"""Colour grade video with ffmpeg.

  python3 grade.py probe CLIP
  python3 grade.py preview CLIP [--out DIR] [--looks natural,warm] [--strength 0.7]
  python3 grade.py apply CLIP --look natural [--strength 0.7] [-o OUT.mp4]

Looks are previewed on stills first (seconds), then the video is encoded once.
iPhone HDR (HLG / PQ) footage is converted to normal SDR first, so it doesn't
blow out or go grey when posted.
"""
import argparse
import json
import os
import subprocess
import sys

LOOKS = {
    # light clean-up: the safe default for real footage
    "natural": "eq=contrast=1.05:brightness=0.01:saturation=1.06",
    "warm": "colorbalance=rs=0.05:bs=-0.05:rm=0.03:bm=-0.03,eq=contrast=1.04:saturation=1.05",
    "cool": "colorbalance=rs=-0.05:bs=0.06:rm=-0.03:bm=0.04,eq=contrast=1.05:saturation=1.02",
    "punchy": "curves=all='0/0 0.25/0.21 0.75/0.81 1/1',eq=saturation=1.18",
    # lifted blacks, soft teal shadows, warm highlights
    "film": "curves=all='0/0.05 0.5/0.5 1/0.95',colorbalance=bs=0.05:rs=-0.02:rh=0.05:bh=-0.04,eq=saturation=0.95",
}
HDR_TRANSFERS = {"arib-std-b67", "smpte2084"}
TONEMAP = ("zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,"
           "tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p")
SDR_TAGS = ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"]


def fail(msg):
    sys.exit(f"error: {msg}")


def run(cmd):
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        fail("ffmpeg failed:\n" + res.stderr[-1500:])
    return res


def probe(path):
    if not os.path.isfile(path):
        fail(f"no such file: {path}")
    res = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
               "stream=width,height,r_frame_rate,pix_fmt,color_transfer:format=duration",
               "-of", "json", path])
    data = json.loads(res.stdout)
    if not data.get("streams"):
        fail("no video stream found")
    s = data["streams"][0]
    s["duration"] = float(data.get("format", {}).get("duration", 0) or 0)
    s["hdr"] = s.get("color_transfer") in HDR_TRANSFERS
    return s


def has_zscale():
    out = subprocess.run(["ffmpeg", "-hide_banner", "-filters"], capture_output=True, text=True).stdout
    return any(line.split()[1:2] == ["zscale"] for line in out.splitlines() if line.strip())


def pre_chain(info):
    """Filters applied before any look: HDR -> SDR when needed, always 8-bit 4:2:0."""
    if info["hdr"]:
        if has_zscale():
            return TONEMAP
        print("warning: this clip is HDR but this ffmpeg has no zscale filter, so it can't be "
              "converted to SDR properly. Colours may look washed out. Switch off HDR Video in "
              "the iPhone camera settings for future clips.", file=sys.stderr)
    return "format=yuv420p"


def look_graph(src, look, strength, out):
    """Filtergraph text: grade [src] with a look, mixed at `strength`, into [out]."""
    if look not in LOOKS:
        fail(f"unknown look '{look}'. Choose from: {', '.join(LOOKS)}")
    s = max(0.0, min(1.0, strength))
    return (f"[{src}]split[{src}o][{src}g];[{src}g]{LOOKS[look]}[{src}l];"
            f"[{src}l][{src}o]blend=all_mode=normal:all_opacity={s:.2f}[{out}]")


def cmd_probe(a):
    info = probe(a.clip)
    print(json.dumps({k: info.get(k) for k in
                      ("width", "height", "r_frame_rate", "pix_fmt", "color_transfer", "duration", "hdr")},
                     indent=2))
    if info["hdr"]:
        print("HDR footage: it will be converted to SDR before grading"
              + ("." if has_zscale() else " (but this ffmpeg can't, see warning above)."))


def cmd_preview(a):
    info = probe(a.clip)
    looks = [l.strip() for l in a.looks.split(",") if l.strip()]
    for l in looks:
        if l not in LOOKS:
            fail(f"unknown look '{l}'. Choose from: {', '.join(LOOKS)}")
    os.makedirs(a.out, exist_ok=True)
    pre = pre_chain(info)
    dur = info["duration"] or 1.0
    rows = []
    for i, frac in enumerate((0.2, 0.5, 0.8)):
        t = f"{dur * frac:.2f}"
        n = len(looks) + 1
        parts = [f"[0:v]{pre},scale=-2:480,split={n}[orig]" + "".join(f"[s{k}]" for k in range(len(looks)))]
        for k, l in enumerate(looks):
            parts.append(look_graph(f"s{k}", l, a.strength, f"l{k}"))
        parts.append("[orig]" + "".join(f"[l{k}]" for k in range(len(looks))) + f"hstack=inputs={n}[row]")
        row = os.path.join(a.out, f"row{i + 1}.jpg")
        run(["ffmpeg", "-y", "-v", "error", "-ss", t, "-i", a.clip, "-filter_complex", ";".join(parts),
             "-map", "[row]", "-frames:v", "1", "-q:v", "3", row])
        rows.append(row)
    sheet = os.path.join(a.out, "sheet.jpg")
    cmd = ["ffmpeg", "-y", "-v", "error"]
    for r in rows:
        cmd += ["-i", r]
    cmd += ["-filter_complex", f"vstack=inputs={len(rows)}", "-q:v", "3", sheet]
    run(cmd)
    print(f"contact sheet: {sheet}")
    print("columns, left to right: original, " + ", ".join(looks))
    print(f"rows: 20%, 50% and 80% of the way through the clip. strength {a.strength}")


def cmd_apply(a):
    info = probe(a.clip)
    out = a.output or os.path.splitext(a.clip)[0] + f"_graded_{a.look}.mp4"
    if os.path.abspath(out) == os.path.abspath(a.clip):
        fail("write to a new file, not over the original")
    graph = f"[0:v]{pre_chain(info)}[p];" + look_graph("p", a.look, a.strength, "g") + ";[g]format=yuv420p[v]"
    run(["ffmpeg", "-y", "-v", "error", "-i", a.clip, "-filter_complex", graph,
         "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
         "-pix_fmt", "yuv420p", *SDR_TAGS, "-c:a", "copy", "-movflags", "+faststart", out])
    print(f"graded: {out}")


def main():
    p = argparse.ArgumentParser(description="Colour grade video with ffmpeg.")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("probe"); s.add_argument("clip"); s.set_defaults(fn=cmd_probe)
    s = sub.add_parser("preview"); s.add_argument("clip")
    s.add_argument("--out", default="previews")
    s.add_argument("--looks", default=",".join(LOOKS))
    s.add_argument("--strength", type=float, default=0.7)
    s.set_defaults(fn=cmd_preview)
    s = sub.add_parser("apply"); s.add_argument("clip")
    s.add_argument("--look", default="natural")
    s.add_argument("--strength", type=float, default=0.7)
    s.add_argument("-o", "--output")
    s.set_defaults(fn=cmd_apply)
    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()

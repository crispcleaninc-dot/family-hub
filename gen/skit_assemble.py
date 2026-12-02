#!/usr/bin/env python3
"""Assemble finished shot clips into the full skit with title, Scripture overlays, end card."""
import os, sys, json, subprocess, shutil, re

os.makedirs("final", exist_ok=True)
manifest = json.load(open("in/skit.json"))

# Scripture overlay text per shot (if any). Gold on black, held for the KJV portion of the clip.
SCRIPTURE = {
  "06": ("Proverbs 6:2 (KJV)", "Thou art snared with the words of thy mouth, thou art taken with the words of thy mouth."),
  "07": ("Numbers 14:28 (KJV)", "As truly as I live, saith the Lord, as ye have spoken in mine ears, so will I do to you."),
  "09": ("1 Kings 8:39 (KJV)", "For thou, even thou only, knowest the hearts of all the children of men."),
  "12": ("Genesis 3:1 (KJV)", "Now the serpent was more subtil than any beast of the field."),
  "13": ("Acts 19:15 (KJV)", "Jesus I know, and Paul I know; but who are ye?"),
  "14": ("1 Kings 18:27 (KJV)", "Cry aloud: for he is a god... peradventure he sleepeth, and must be awaked."),
  "19": ("Matthew 12:36 (KJV)", "Every idle word that men shall speak, they shall give account thereof in the day of judgment."),
  "25": ("Matthew 12:34 (KJV)", "For out of the abundance of the heart the mouth speaketh."),
}

def mk_card(text_lines, out, dur, bg="black", fg="gold", sub_fg="white"):
    """Build a title/end/scripture card as a dur-second mp4."""
    filter_parts = []
    for i,(t,sz,c) in enumerate(text_lines):
        y = f"(h/2)+{(i-len(text_lines)//2)*120}"
        esc = t.replace(":","\\:").replace("'","\\'")
        filter_parts.append(f"drawtext=text='{esc}':fontcolor={c}:fontsize={sz}:x=(w-text_w)/2:y={y}:fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf")
    vf = ",".join(filter_parts)
    subprocess.run([
        "ffmpeg","-y","-f","lavfi","-i",f"color=c={bg}:s=1280x720:d={dur}",
        "-vf", vf, "-c:v","libx264","-pix_fmt","yuv420p","-t",str(dur), out
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def with_corner(inp, out, label="Dramatization · AI-made video and voices"):
    esc = label.replace(":","\\:").replace("'","\\'")
    subprocess.run([
      "ffmpeg","-y","-i",inp,
      "-vf",f"drawtext=text='{esc}':fontcolor=white@0.7:fontsize=18:x=20:y=h-th-20",
      "-c:a","copy", out
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def with_scripture(inp, out, ref, txt):
    # Hold a lower-third overlay for the clip, gold text
    esc_ref = ref.replace(":","\\:").replace("'","\\'")
    esc_txt = txt.replace(":","\\:").replace("'","\\'").replace(",",", ")
    # Split long text into 2 lines by width
    vf = (
      f"drawbox=x=0:y=h-180:w=iw:h=180:color=black@0.7:t=fill,"
      f"drawtext=text='{esc_ref}':fontcolor=gold:fontsize=28:x=40:y=h-160:fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf,"
      f"drawtext=text='{esc_txt}':fontcolor=gold:fontsize=24:x=40:y=h-110:fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
    )
    subprocess.run(["ffmpeg","-y","-i",inp,"-vf",vf,"-c:a","copy",out], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

# Title card
mk_card([
  ("GENERATION vs. GENERATION", 60, "gold"),
  ("Episode 1", 36, "white"),
  ("Do Demons Understand Sarcasm?", 44, "gold"),
], "final/00_title.mp4", 3)

# Build per-shot normalized clips
clips = ["final/00_title.mp4"]
for rec in manifest:
    sid = rec["id"]; who = rec["who"]
    src = f"out/{sid}_s2v.mp4"
    if not os.path.exists(src):
        print(f"skip missing shot {sid}"); continue
    base = f"final/{sid}_base.mp4"
    # Normalize to 1280x720 30fps
    subprocess.run(["ffmpeg","-y","-i",src,"-vf","scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2:black,fps=30","-c:v","libx264","-c:a","aac","-ar","48000","-ac","2",base], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    out_clip = f"final/{sid}.mp4"
    with_corner(base, out_clip)
    if sid in SCRIPTURE:
        ref, txt = SCRIPTURE[sid]
        scripted = f"final/{sid}_scr.mp4"
        with_scripture(out_clip, scripted, ref, txt)
        clips.append(scripted)
    else:
        clips.append(out_clip)

# End card
mk_card([
  ("Subscribe @CommunityCovenantApp", 36, "gold"),
  ("Faith & Findings Forum", 30, "white"),
  ("covenant.crispusmundo.com", 26, "white"),
], "final/99_end.mp4", 5)
clips.append("final/99_end.mp4")

# Concat
with open("final/list.txt","w") as f:
    for c in clips: f.write(f"file '{os.path.basename(c)}'\n")
subprocess.run(["ffmpeg","-y","-f","concat","-safe","0","-i","final/list.txt","-c","copy","final/GvG_Ep1_FULL.mp4"], check=True, cwd=".", stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print("built final/GvG_Ep1_FULL.mp4", os.path.getsize("final/GvG_Ep1_FULL.mp4"), "bytes")

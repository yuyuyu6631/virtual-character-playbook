"""Zoe 2026-12-23 evening photo-animation video.

Source: same-day iced-coffee photo set (grey cardigan + black long skirt).
Shots deliberately exclude 组图03 (hand close-up) to keep the anti-AI
blacklist at zero hits: full-body / wide / side profile / still life / back.
Music: Mixkit "Sleepy Cat" by Alejandro Magaña (free license, no attribution
required), offset 15s. Street/convenience-store ambience is synthesized
(pink + brown noise) and sits ~8 dB under the music.
Targets: music layer ~-22 LUFS, ambience ~8 dB under it (~-30 LUFS),
total ~-21 LUFS (a -23 music layer + ambience 8 dB under sums to only
~-22.4 LUFS, so the music sits ~1 dB hotter to land the total near -21).
"""
import json
import os
import re
import subprocess

BASE = os.path.expanduser("~/workspace/goals/ip/files/资产库")
SRC = f"{BASE}/待发布库存/2026-12-23-图文03-下楼买冰咖啡"
OUT = f"{BASE}/待发布库存/2026-12-23-视频-照片动态化-冰咖啡"
MUSIC = f"{BASE}/音乐库/Sleepy-Cat-Alejandro-Magana-Mixkit.mp3"
MUSIC_OFFSET = 15          # seconds into the track
MUSIC_GAIN_DB = -10.0      # raw segment -11.2 LUFS -> ~-22 LUFS after fades
AMBIENCE_VOLUME = 0.68     # calibrated to ~-30 LUFS (see printed QC)

# shot: file, Ken Burns mode
shots = [
    ("组图01.jpg", "in"),    # full body on tree-lined street, slow push
    ("组图02.jpg", "panR"),  # wide shot, small figure, pan right
    ("组图04.jpg", "out"),   # side profile in tree shade, pull back
    ("组图05.jpg", "panL"),  # bench still life (coffee + onigiri), pan left
    ("组图06.jpg", "in"),    # back view walking away, slow push
]
FPS = 30
DUR = 2.6
FR = int(FPS * DUR)
TOTAL = DUR * len(shots) - 0.5 * (len(shots) - 1)  # 11.0s with 0.5s xfades


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr[-3000:])
    return r


def loudness(args):
    """Integrated loudness (LUFS) + true peak of an ffmpeg audio source."""
    r = subprocess.run(
        ["ffmpeg"] + args + ["-af", "loudnorm=print_format=json", "-f", "null", "-"],
        capture_output=True, text=True)
    m = re.search(r"\{\s*\"input_i\".*?\}", r.stderr, re.S)
    d = json.loads(m.group(0))
    return float(d["input_i"]), float(d["input_tp"])


# --- video segments: Ken Burns + handheld micro-drift + grain + vignette ---
segs = []
for i, (f, mode) in enumerate(shots):
    seg = f"/tmp/zoe23_seg{i}.mp4"
    segs.append(seg)
    if os.environ.get("REUSE_VIDEO") and os.path.exists(seg):
        continue
    if mode == "in":
        z = f"1.02+0.07*on/{FR}"
    elif mode == "out":
        z = f"1.09-0.07*on/{FR}"
    else:
        z = "1.08"
    drift_x = f"+6*sin(on/17+{i})"
    drift_y = f"+4*sin(on/23+{i*2})"
    if mode == "panR":
        drift_x = f"+(on/{FR}-0.5)*90"
    if mode == "panL":
        drift_x = f"+(0.5-on/{FR})*90"
        drift_y = f"+(0.5-on/{FR})*60"
    vf = (f"scale=2160:3840:flags=lanczos,"
          f"zoompan=z='{z}':x='iw/2-(iw/zoom/2){drift_x}'"
          f":y='ih/2-(ih/zoom/2){drift_y}':d={FR}:s=1080x1920:fps={FPS},"
          f"eq=saturation=0.94:contrast=1.02:brightness=-0.01,"
          f"noise=alls=7:allf=t+u,vignette=angle=PI/5.2,format=yuv420p")
    run(["ffmpeg", "-y", "-loop", "1", "-i", f"{SRC}/{f}", "-vf", vf,
         "-t", str(DUR), "-c:v", "libx264", "-preset", "medium",
         "-crf", "19", "-r", str(FPS), seg])
    print("seg", i, f, mode)

# --- xfade chain (0.5s dissolves) -> silent video ---
video_only = "/tmp/zoe23_video.mp4"
if not (os.environ.get("REUSE_VIDEO") and os.path.exists(video_only)):
    inputs = []
    for s in segs:
        inputs += ["-i", s]
    fc, prev, offset = "", "0:v", DUR - 0.5
    for i in range(1, len(segs)):
        fc += (f"[{prev}][{i}:v]xfade=transition=fade:duration=0.5"
               f":offset={offset:.2f}[v{i}];")
        prev, offset = f"v{i}", offset + DUR - 0.5
    run(["ffmpeg", "-y"] + inputs +
        ["-filter_complex", fc.rstrip(";"), "-map", f"[{prev}]",
         "-c:v", "libx264", "-preset", "medium", "-crf", "19",
         "-pix_fmt", "yuv420p", "-movflags", "+faststart",
         "-t", str(TOTAL), video_only])
    print("video", TOTAL, "s")

# --- synthesized street / convenience-store ambience ---
# pink noise (air, leaves, distant shop hum) + brown noise (far traffic swell)
amb = "/tmp/zoe23_ambience.wav"
amb_fc = (
    f"anoisesrc=color=pink:duration={TOTAL}:sample_rate=48000:amplitude=0.5,"
    f"lowpass=f=520,highpass=f=70,tremolo=f=0.17:d=0.3[p];"
    f"anoisesrc=color=brown:duration={TOTAL}:sample_rate=48000:amplitude=0.5,"
    f"lowpass=f=200,highpass=f=45,tremolo=f=0.11:d=0.55[b];"
    f"[p][b]amix=inputs=2:normalize=0,volume={AMBIENCE_VOLUME},"
    f"afade=t=in:d=1.2,afade=t=out:st={TOTAL-1.5}:d=1.5[a]")
run(["ffmpeg", "-y", "-filter_complex", amb_fc, "-map", "[a]",
     "-c:a", "pcm_s16le", amb])

# --- music layer (fades + calibrated gain) ---
music_wav = "/tmp/zoe23_music.wav"
run(["ffmpeg", "-y", "-ss", str(MUSIC_OFFSET), "-t", str(TOTAL), "-i", MUSIC,
     "-af", f"aresample=48000,volume={MUSIC_GAIN_DB}dB,"
            f"afade=t=in:d=0.8,afade=t=out:st={TOTAL-1.8}:d=1.8",
     "-c:a", "pcm_s16le", music_wav])

# --- final mux: video stream copy + mixed audio ---
run(["ffmpeg", "-y", "-i", video_only, "-i", music_wav, "-i", amb,
     "-filter_complex", "[1:a][2:a]amix=inputs=2:normalize=0[a]",
     "-map", "0:v", "-map", "[a]", "-c:v", "copy",
     "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
     "-t", str(TOTAL), f"{OUT}/final.mp4"])

# --- cover: full-body frame, same grade, no text overlay ---
run(["ffmpeg", "-y", "-i", f"{SRC}/组图01.jpg",
     "-vf", "eq=saturation=0.94:contrast=1.02:brightness=-0.01,"
            "noise=alls=5:allf=u,vignette=angle=PI/5.2",
     "-frames:v", "1", "-q:v", "2", f"{OUT}/cover.jpg"])

for label, args in [("music layer", ["-i", music_wav]),
                    ("ambience", ["-i", amb]),
                    ("final total", ["-i", f"{OUT}/final.mp4"])]:
    i, tp = loudness(args)
    print(f"{label}: {i:.1f} LUFS, true peak {tp:.1f} dBTP")
print("OK", f"{OUT}/final.mp4", f"{OUT}/cover.jpg")

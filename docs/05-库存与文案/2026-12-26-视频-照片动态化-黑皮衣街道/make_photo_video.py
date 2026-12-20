"""Zoe 2026-12-26 evening photo-animation video.

Source: same-day black leather jacket street set (noon image-text 06), same outfit
continuity, shot order differs from noon set and 02.jpg (hand close-up
holding iced coffee) is excluded -> anti-AI blacklist zero hits.
Order: convenience store side view / tree-lined street full walk /
stone bench still life / side profile / far back view.
Music: "Valley Sunset" Alejandro Magana (Ambient, Mixkit free license,
no attribution), offset 15s to avoid weak 0-5s opening. Street ambience
synthesized (pink+brown noise) ~8 dB under music. Music ~-22 LUFS,
ambience ~-30, total ~-21 LUFS. No dialogue, no facial animation.
"""
import json, os, re, subprocess

BASE = os.path.expanduser("~/workspace/goals/ip/files/资产库")
SRC = f"{BASE}/待发布库存/2026-12-26-图文06-黑皮衣街道"
OUT = f"{BASE}/待发布库存/2026-12-26-视频-照片动态化-黑皮衣街道"
MUSIC = f"{BASE}/音乐库/Valley-Sunset-Alejandro-Magana-Mixkit.mp3"
MUSIC_OFFSET = 15
MUSIC_GAIN_DB = -4.2       # raw segment -17.5 LUFS -> ~-22 LUFS after fades
AMBIENCE_VOLUME = 0.68
TAG = "zoe26"

shots = [
    ("05.jpg", "in"),    # convenience store side view holding iced coffee, push
    ("01.jpg", "panR"),  # full-body walk on tree-lined street, pan right
    ("04.jpg", "out"),   # stone bench still life (coffee + black bag), pull
    ("03.jpg", "panL"),  # side profile in tree shade, pan left
    ("06.jpg", "out"),   # far back view on tree-lined path, pull back
]
FPS, DUR = 30, 2.6
FR = int(FPS * DUR)
TOTAL = DUR * len(shots) - 0.5 * (len(shots) - 1)  # 11.0s

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr[-3000:])
    return r

def loudness(args):
    r = subprocess.run(["ffmpeg"] + args + ["-af", "loudnorm=print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    d = json.loads(re.search(r"\{\s*\"input_i\".*?\}", r.stderr, re.S).group(0))
    return float(d["input_i"]), float(d["input_tp"])

segs = []
for i, (f, mode) in enumerate(shots):
    seg = f"/tmp/{TAG}_seg{i}.mp4"; segs.append(seg)
    z = f"1.02+0.07*on/{FR}" if mode == "in" else f"1.09-0.07*on/{FR}" if mode == "out" else "1.08"
    drift_x, drift_y = f"+6*sin(on/17+{i})", f"+4*sin(on/23+{i*2})"
    if mode == "panR": drift_x = f"+(on/{FR}-0.5)*90"
    if mode == "panL":
        drift_x = f"+(0.5-on/{FR})*90"; drift_y = f"+(0.5-on/{FR})*60"
    vf = (f"scale=2160:3840:flags=lanczos,"
          f"zoompan=z='{z}':x='iw/2-(iw/zoom/2){drift_x}':y='ih/2-(ih/zoom/2){drift_y}'"
          f":d={FR}:s=1080x1920:fps={FPS},"
          f"eq=saturation=0.94:contrast=1.02:brightness=-0.01,"
          f"noise=alls=7:allf=t+u,vignette=angle=PI/5.2,format=yuv420p")
    run(["ffmpeg", "-y", "-loop", "1", "-i", f"{SRC}/{f}", "-vf", vf, "-t", str(DUR),
         "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-r", str(FPS), seg])
    print("seg", i, f, mode)

video_only = f"/tmp/{TAG}_video.mp4"
inputs = []
for s in segs: inputs += ["-i", s]
fc, prev, offset = "", "0:v", DUR - 0.5
for i in range(1, len(segs)):
    fc += f"[{prev}][{i}:v]xfade=transition=fade:duration=0.5:offset={offset:.2f}[v{i}];"
    prev, offset = f"v{i}", offset + DUR - 0.5
run(["ffmpeg", "-y"] + inputs + ["-filter_complex", fc.rstrip(";"), "-map", f"[{prev}]",
     "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
     "-movflags", "+faststart", "-t", str(TOTAL), video_only])
print("video", TOTAL, "s")

amb = f"/tmp/{TAG}_ambience.wav"
amb_fc = (f"anoisesrc=color=pink:duration={TOTAL}:sample_rate=48000:amplitude=0.5,"
          f"lowpass=f=520,highpass=f=70,tremolo=f=0.17:d=0.3[p];"
          f"anoisesrc=color=brown:duration={TOTAL}:sample_rate=48000:amplitude=0.5,"
          f"lowpass=f=200,highpass=f=45,tremolo=f=0.11:d=0.55[b];"
          f"[p][b]amix=inputs=2:normalize=0,volume={AMBIENCE_VOLUME},"
          f"afade=t=in:d=1.2,afade=t=out:st={TOTAL-1.5}:d=1.5[a]")
run(["ffmpeg", "-y", "-filter_complex", amb_fc, "-map", "[a]", "-c:a", "pcm_s16le", amb])

music_wav = f"/tmp/{TAG}_music.wav"
run(["ffmpeg", "-y", "-ss", str(MUSIC_OFFSET), "-t", str(TOTAL), "-i", MUSIC,
     "-af", f"aresample=48000,volume={MUSIC_GAIN_DB}dB,afade=t=in:d=0.8,afade=t=out:st={TOTAL-1.8}:d=1.8",
     "-c:a", "pcm_s16le", music_wav])

run(["ffmpeg", "-y", "-i", video_only, "-i", music_wav, "-i", amb,
     "-filter_complex", "[1:a][2:a]amix=inputs=2:normalize=0[a]",
     "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
     "-movflags", "+faststart", "-t", str(TOTAL), f"{OUT}/final.mp4"])

run(["ffmpeg", "-y", "-i", f"{SRC}/05.jpg",
     "-vf", "eq=saturation=0.94:contrast=1.02:brightness=-0.01,noise=alls=5:allf=u,vignette=angle=PI/5.2",
     "-frames:v", "1", "-q:v", "2", f"{OUT}/cover.jpg"])

for label, args in [("music layer", ["-i", music_wav]), ("ambience", ["-i", amb]),
                    ("final total", ["-i", f"{OUT}/final.mp4"])]:
    i, tp = loudness(args)
    print(f"{label}: {i:.1f} LUFS, true peak {tp:.1f} dBTP")
print("OK", f"{OUT}/final.mp4", f"{OUT}/cover.jpg")

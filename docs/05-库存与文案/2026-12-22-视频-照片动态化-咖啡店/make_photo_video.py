import subprocess, os
SRC="/home/hatch/workspace/goals/ip/files/资产库/待发布库存/2026-12-22-图文02-咖啡店窗边"
OUT="/home/hatch/workspace/goals/ip/files/资产库/待发布库存/2026-12-22-视频-照片动态化-咖啡店"
# shot: file, zoom start->end direction via zoompan expr, pan drift
shots=[
 ("02.jpg","in"),   # window seat medium, slow push
 ("03.jpg","panR"), # POV coffee
 ("04.jpg","out"),  # side profile pull back
 ("05.jpg","panL"), # book still life
 ("06.jpg","in"),   # back leaving push
]
FPS=30; DUR=2.6; FR=int(FPS*DUR)
segs=[]
for i,(f,mode) in enumerate(shots):
    seg=f"/tmp/seg{i}.mp4"; segs.append(seg)
    if mode=="in":  z=f"1.02+0.07*on/{FR}"
    elif mode=="out": z=f"1.09-0.07*on/{FR}"
    else: z="1.08"
    # center with slight handheld drift (sinusoidal, few px at output scale -> in zoompan coords)
    drift_x = f"+6*sin(on/17+{i})" if mode!="panR" else f"+(on/{FR}-0.5)*90"
    drift_y = f"+4*sin(on/23+{i*2})" if mode!="panL" else f"+(0.5-on/{FR})*60"
    if mode=="panL": drift_x=f"+(0.5-on/{FR})*90"
    vf=(f"scale=2160:3840:flags=lanczos,"
        f"zoompan=z='{z}':x='iw/2-(iw/zoom/2){drift_x}':y='ih/2-(ih/zoom/2){drift_y}':d={FR}:s=1080x1920:fps={FPS},"
        f"eq=saturation=0.94:contrast=1.02:brightness=-0.01,"
        f"noise=alls=7:allf=t+u,vignette=angle=PI/5.2,format=yuv420p")
    subprocess.run(["ffmpeg","-y","-loop","1","-i",f"{SRC}/{f}","-vf",vf,"-t",str(DUR),
                    "-c:v","libx264","-preset","medium","-crf","19","-r",str(FPS),seg],
                   check=True,capture_output=True)
    print("seg",i,f,mode)
# xfade chain, fade 0.5s
inputs=[]
for s in segs: inputs+=["-i",s]
fc=""; prev="0:v"; offset=DUR-0.5
for i in range(1,len(segs)):
    fc+=f"[{prev}][{i}:v]xfade=transition=fade:duration=0.5:offset={offset:.2f}[v{i}];"
    prev=f"v{i}"; offset+=DUR-0.5
total=DUR*len(segs)-0.5*(len(segs)-1)
# cafe room tone: pink noise lowpassed + slow swell + faint high air, fade in/out
fc+=(f"anoisesrc=color=pink:duration={total}:sample_rate=48000:amplitude=0.5,"
     f"lowpass=f=420,highpass=f=60,tremolo=f=0.13:d=0.35,volume=0.16,"
     f"afade=t=in:d=1.2,afade=t=out:st={total-1.5}:d=1.5[a]")
cmd=["ffmpeg","-y"]+inputs+["-filter_complex",fc,"-map",f"[{prev}]","-map","[a]",
     "-c:v","libx264","-preset","medium","-crf","19","-pix_fmt","yuv420p",
     "-c:a","aac","-b:a","128k","-movflags","+faststart","-t",str(total),f"{OUT}/final.mp4"]
r=subprocess.run(cmd,capture_output=True,text=True)
print(r.stderr[-2000:] if r.returncode else "OK total",total)

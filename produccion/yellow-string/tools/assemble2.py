#!/usr/bin/env python3
"""EDL -> final film with native clip audio + score. Usage: assemble2.py edl.json out.mp4
edl = {"music": path, "music_gain": 0.8, "music_offset": 0.0,
       "clips": [{"src", "in", "out", "gain": 1.0, "flash": [t...]}...],
       "title": {"text": "YELLOW STRING", "dur": 4.0}}
Video: each clip trimmed, scaled to 1920x1080 lanczos + CAS, 24 fps, hard cuts; title card on black
(off-white serif text + a short slack yellow line) appended; Higgsfield watermark over everything.
Audio: native clip audio (per-clip gain) concatenated + score from music_offset, music silent under
the title card; loudness-normalised to -14 LUFS."""
import json, subprocess, sys
from pathlib import Path

D = Path(__file__).resolve().parent.parent
WM = D / 'wm' / 'wm_16_9.png'
FONT = '/usr/share/fonts/truetype/ebgaramond/EBGaramond12-Regular.ttf'
W, H, FPS = 1920, 1080, 24


def main(edl_path, out):
    e = json.load(open(edl_path))
    clips, t = e['clips'], e.get('title')
    args, fc = ['ffmpeg', '-hide_banner', '-y'], []
    for i, c in enumerate(clips):
        args += ['-i', c['src']]
        v = (f"[{i}:v]trim={c['in']}:{c['out']},setpts=PTS-STARTPTS,fps={FPS},"
             f"scale={W}:{H}:flags=lanczos:force_original_aspect_ratio=increase,crop={W}:{H},"
             f"cas={c.get('cas', 0.4)},eq=saturation={c.get('sat', 1.0)},setsar=1")
        for ft in c.get('flash', []):
            a = ft - c['in']
            v += f",drawbox=0:0:iw:ih:white@0.9:fill:enable='between(t,{a:.3f},{a + 2 / FPS:.3f})'"
        fc.append(v + f'[v{i}]')
        fc.append(f"[{i}:a]atrim={c['in']}:{c['out']},asetpts=PTS-STARTPTS,aresample=48000,"
                  f"aformat=channel_layouts=stereo,volume={c.get('gain', 1.0)}[a{i}]")
    n = len(clips)
    total = sum(c['out'] - c['in'] for c in clips)
    parts_v = ''.join(f'[v{i}]' for i in range(n))
    parts_a = ''.join(f'[a{i}]' for i in range(n))
    if t:
        td = t['dur']
        txt = t['text'].replace(':', r'\:')
        fc.append(f"color=c=black:s={W}x{H}:r={FPS}:d={td},"
                  f"drawtext=fontfile={FONT}:text='{txt}':fontcolor=0xEDE6D6:fontsize=76:"
                  f"x=(w*0.12):y=(h*0.44):alpha='min(1,t/0.6)',"
                  f"drawbox=x=iw*0.12+150:y=ih*0.53:w=4:h=120:color=0xFFD400:t=fill:enable='gte(t,0.6)',"
                  f"setsar=1[vt]")
        fc.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{td}[at]")
        parts_v += '[vt]'; parts_a += '[at]'; n_all = n + 1; total += td
    else:
        n_all = n
    fc.append(f'{parts_v}concat=n={n_all}:v=1:a=0[cat]')
    fc.append(f'{parts_a}concat=n={n_all}:v=0:a=1[nat]')
    k = n
    args += ['-i', str(WM), '-ss', str(e.get('music_offset', 0)), '-i', e['music']]
    fc.append(f'[{k}:v]scale={W}:{H}[wm]')
    fc.append('[cat][wm]overlay=0:0:format=auto,format=yuv420p[vout]')
    mend = total - (t['dur'] if t else 0)
    fc.append(f"[{k + 1}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{mend},"
              f"volume={e.get('music_gain', 0.8)},apad=whole_dur={total}[mus]")
    fc.append('[nat][mus]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.0:LRA=11[aout]')
    args += ['-filter_complex', ';'.join(fc), '-map', '[vout]', '-map', '[aout]',
             '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-profile:v', 'high', '-r', str(FPS),
             '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', out]
    subprocess.run(args, check=True)
    print(f'{out}: {total:.2f}s')


if __name__ == '__main__':
    main(*sys.argv[1:3])

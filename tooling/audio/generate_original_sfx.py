#!/usr/bin/env python3
"""Create original short TIKORA UI sound cues using only Python's standard library.
No network calls, paid APIs, model downloads or external samples are used.
"""
from __future__ import annotations
import hashlib, json, math, os, random, struct, wave
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"assets"/"sound-effects"/"procedural-original"
RATE=48000
DURATION=2.4
SEED=270127

CUES=[
 {"id":"sfx-gift-prism-shimmer","name":"Gift Prism Shimmer","notes":[(880,.00,.30),(1174,.10,.34),(1568,.21,.42),(1760,.34,.65)],"wave":"sine","gain":.42,"noise":.045,"tail":.9},
 {"id":"sfx-coin-soft-chime","name":"Coin Soft Chime","notes":[(1318,.00,.36),(1760,.08,.55),(2093,.18,.82)],"wave":"sine","gain":.34,"noise":.015,"tail":1.1},
 {"id":"sfx-live-session-start","name":"LIVE Session Start","notes":[(392,.00,.22),(523,.15,.25),(659,.30,.3),(784,.45,.62)],"wave":"triangle","gain":.30,"noise":.01,"tail":.7},
 {"id":"sfx-action-success","name":"Action Success","notes":[(659,.00,.20),(880,.13,.25),(1174,.27,.52)],"wave":"sine","gain":.32,"noise":.01,"tail":.55},
 {"id":"sfx-notification-orbit","name":"Notification Orbit","notes":[(988,.00,.22),(1480,.12,.42)],"wave":"sine","gain":.27,"noise":.008,"tail":.5},
]

def envelope(t:float,d:float,tail:float)->float:
    if t<0 or t>d+tail:return 0.0
    attack=min(1.0,t/.012)
    sustain=1.0 if t<d else max(0.0,1.0-(t-d)/tail)
    return attack*sustain

def sample(freq:float,t:float,kind:str)->float:
    phase=2*math.pi*freq*t
    if kind=="triangle":return (2/math.pi)*math.asin(math.sin(phase))
    return math.sin(phase)

def build(cue:dict)->dict:
    rng=random.Random(SEED+sum(map(ord,cue["id"])))
    frames=int(DURATION*RATE)
    mono=[]
    peak=0.0
    for i in range(frames):
        t=i/RATE
        value=0.0
        for freq,start,dur in cue["notes"]:
            local=t-start
            env=envelope(local,dur,cue["tail"])
            if env:
                # Carefully controlled harmonic partials add bell-like character.
                tone=sample(freq,local,cue["wave"])
                tone+=.24*sample(freq*2.01,local,"sine")
                tone+=.08*sample(freq*3.98,local,"sine")
                value+=tone*env
        # Very quiet deterministic high-frequency sparkle; no recorded samples.
        if cue["noise"]:
            sparkle=(rng.random()*2-1)*cue["noise"]*max(0.0,1-t/DURATION)
            value+=sparkle
        value*=cue["gain"]
        mono.append(value)
        peak=max(peak,abs(value))
    normalizer=.82/peak if peak>.82 else 1.0
    path=OUT/(cue["id"]+".wav")
    path.parent.mkdir(parents=True,exist_ok=True)
    # Stereo with a very subtle deterministic width/pan modulation.
    with wave.open(str(path),"wb") as wav:
        wav.setnchannels(2);wav.setsampwidth(2);wav.setframerate(RATE)
        frames_out=bytearray()
        for i,v in enumerate(mono):
            t=i/RATE
            pan=.5+.12*math.sin(2*math.pi*.22*t)
            left=max(-1,min(1,v*normalizer*math.sqrt(1-pan)))
            right=max(-1,min(1,v*normalizer*math.sqrt(pan)))
            frames_out.extend(struct.pack("<hh",int(left*32767),int(right*32767)))
        wav.writeframes(frames_out)
    digest=hashlib.sha256(path.read_bytes()).hexdigest()
    return {"assetId":cue["id"],"name":cue["name"],"file":path.relative_to(ROOT).as_posix(),
      "format":"WAV PCM 16-bit stereo","sampleRateHz":RATE,"durationSeconds":DURATION,
      "sha256":digest,"status":"draft","rightsStatus":"originally-synthesized-by-tikora-build-script",
      "notes":"Original synthesized sound cue. Requires loudness, true-peak, device, accessibility and creative review before production."}

def main()->None:
    records=[build(c) for c in CUES]
    manifest={"schemaVersion":"1.0.0","variant":"tikora-original","generator":"tooling/audio/generate_original_sfx.py",
      "dependencies":"Python standard library only","networkAccess":False,"paidServices":False,"assets":records}
    (OUT/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
    print(f"Generated {len(records)} original TIKORA WAV sound cues at {OUT}")

if __name__=="__main__":main()

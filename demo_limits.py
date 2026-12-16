"""Resource constraints for the public demo, not production security or real authentication."""
import os, json, subprocess, math, time, threading
from pathlib import Path
from collections import deque
PUBLIC=os.getenv('CARE_PUBLIC_DEMO')=='1'
MAX_BYTES=12*1024*1024
MAX_DURATION=15
MAX_PIXELS=1280*720
SESSION_TTL=30*60
MAX_SESSIONS=24
MAX_JOBS=5
MAX_UPLOADS=4
TIMES=deque()
INFERENCE=threading.Lock()
def try_admit():
    # One in-flight task; at most six admitted tasks in a rolling minute.
    if not INFERENCE.acquire(blocking=False):return False
    now=time.monotonic()
    while TIMES and TIMES[0]<=now-60:TIMES.popleft()
    if PUBLIC and len(TIMES)>=6:
        INFERENCE.release();return False
    TIMES.append(now)
    return True
def validate_video(p):
    with open(p,'rb') as f: head=f.read(12)
    if len(head)<12 or head[4:8]!=b'ftyp':raise ValueError('Use a short H.264 MP4 file.')
    report=subprocess.run(['ffprobe','-v','error','-protocol_whitelist','file,pipe','-show_streams','-show_format','-of','json',str(p)],capture_output=True,check=True,timeout=8)
    info=json.loads(report.stdout)
    vids=[s for s in info.get('streams',[]) if s.get('codec_type')=='video']
    if len(vids)!=1:raise ValueError('Exactly one video track is required.')
    s=vids[0];dur=float(info.get('format',{}).get('duration',0));w=int(s.get('width',0));h=int(s.get('height',0))
    fps_str=s.get('avg_frame_rate','0/1');a,b=map(float,fps_str.split('/'));fps=a/b if b>0 else 0
    if s.get('codec_name')!='h264' or not (0<dur<=MAX_DURATION) or not (0<w<=1280 and 0<h<=1280 and w*h<=MAX_PIXELS) or not (0<fps<=30):
        raise ValueError('Use H.264 MP4, ≤15 seconds, ≤720p-equivalent pixels, ≤30 fps.')
    if s.get('pix_fmt') not in ('yuv420p','yuvj420p'):raise ValueError('Use standard 8-bit H.264 video.')

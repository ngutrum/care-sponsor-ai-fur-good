"""Compose two separately licensed videos. Synthetic room, real animal pixels.
Identity truth is the source-video identity, not a detector or manual label."""
import cv2, numpy as np, subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def compose(out,start=3,length=12,swap_at=6,unknown=False,seed=0):
    # Two source streams. Their rectangular arrangement is explicitly synthetic.
    c=[cv2.VideoCapture(str(ROOT/'assets'/f'{n}.mp4')) for n in ('black','groom')]
    fps=8;w,h=960,346
    for cap in c:cap.set(cv2.CAP_PROP_POS_MSEC,1000*start)
    tags=[cv2.aruco.generateImageMarker(cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_APRILTAG_36h11),i,54) for i in (1,2)]
    ff=subprocess.Popen(['ffmpeg','-nostdin','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r',str(fps),'-i','-','-an','-map_metadata','-1','-c:v','libx264','-pix_fmt','yuv420p','-preset','fast','-movflags','+faststart',str(out)],stdin=subprocess.PIPE)
    try:
        for i in range(int(length*fps)):
            images=[]
            for cap in c:
                target=int((start+i/fps)*cap.get(cv2.CAP_PROP_FPS))
                while int(cap.get(cv2.CAP_PROP_POS_FRAMES))<target:cap.grab()
                ok,f=cap.read()
                if not ok:raise RuntimeError('fixture clip too short')
                images.append(cv2.resize(f,(472,264)))
            if i/fps>=swap_at:images.reverse()
            f=np.full((h,w,3),234,np.uint8)
            f[4:268,4:476]=images[0];f[4:268,484:956]=images[1]
            for j,x in enumerate([210,690]):
                f[276:342,x-6:x+60]=255
                f[282:336,x:x+54]=cv2.cvtColor(tags[j],cv2.COLOR_GRAY2BGR)
            ff.stdin.write(f.tobytes())
    finally:
        for cap in c:cap.release()
        ff.stdin.close();assert ff.wait()==0
if __name__=='__main__':compose(ROOT/'assets/room.mp4')

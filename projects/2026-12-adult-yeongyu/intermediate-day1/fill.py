"""Mark's fast hands and cuffs, which the matte leaves see-through: found with a second person detector, shaped by the difference from his empty room (room.py)."""
import cv2,numpy as np,mediapipe as mp
from mediapipe.tasks.python import vision,BaseOptions
S=vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path='/Users/gimminju/Video-Edit/tools/models/selfie_multiclass.tflite'),output_confidence_masks=True,output_category_mask=False))
def guided(I,p,r,e):
    b=lambda x:cv2.boxFilter(x,-1,(r,r)); g=cv2.cvtColor(I,cv2.COLOR_RGB2GRAY).astype(np.float32)/255
    # colour guide, one channel at a time then the best fit
    mg,mp_=b(g),b(p); a=(b(g*p)-mg*mp_)/(b(g*g)-mg*mg+e); q=mp_-a*mg; return b(a)*g+b(q)
_r=np.load(__import__('os').environ.get('ROOM','room.npz')); ROOM,KN=_r['med'],_r['known'].astype(np.float32)
def fill(o,a):
    """o rgb uint8 1080p, a float alpha. Adds the parts of him (moving hands) that the matte left see-through."""
    s=cv2.resize(o,(960,540),interpolation=cv2.INTER_AREA); r=S.segment(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.ascontiguousarray(s))).confidence_masks
    p=1-cv2.resize(np.squeeze(r[0].numpy_view()),(960,540)); al=cv2.resize(a,(960,540),interpolation=cv2.INTER_AREA)
    miss=((cv2.erode(p,np.ones((9,9)))>.8)&(al<.8)).astype(np.uint8); n,lb,st,_=cv2.connectedComponentsWithStats(miss); k=np.zeros_like(miss)
    for i in range(1,n):
        if st[i,4]>250: k[lb==i]=1
    if not k.any(): return a,0
    pc=cv2.morphologyEx(p,cv2.MORPH_CLOSE,np.ones((31,31))); part=((pc>.45)&(al<.85)&(al>.12)).astype(np.uint8)|k   # half see-through parts that touch a missing one
    n1,l1,_,_=cv2.connectedComponentsWithStats(part); u=np.unique(l1[k>0]); k=np.isin(l1,u[u>0]).astype(np.uint8); p=np.where(cv2.dilate(((al>.12)&(al<.85)).astype(np.uint8)&k,np.ones((9,9)))>0,np.maximum(p,np.clip(pc*1.6,0,1)),p)
    q=np.clip((guided(s,p.astype(np.float32),17,1e-3)-.35)/.4,0,1); z=cv2.GaussianBlur(cv2.dilate(k,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(81,81))).astype(np.float32),(21,21),0)
    far=cv2.GaussianBlur(cv2.dilate(k,np.ones((171,171))).astype(np.float32),(31,31),0)
    # fast fingertips: difference from the empty room, allowing for small changes in the light
    f=s.astype(np.float32); out=(p<.05)&(al<.02)&(KN>0); g=np.median(f[out][::50]/np.maximum(ROOM[out][::50],1),0) if out.sum()>5000 else np.ones(3); d=np.abs(cv2.GaussianBlur(f-ROOM*g,(5,5),0)); d=d.max(2)
    df=np.clip((d-20)/26,0,1).astype(np.float32); df=cv2.morphologyEx(df,cv2.MORPH_OPEN,np.ones((5,5))); df=cv2.GaussianBlur(cv2.morphologyEx(df,cv2.MORPH_CLOSE,np.ones((9,9))),(3,3),0)*KN
    big=(df>.5).astype(np.uint8); n2,l2,s2,_=cv2.connectedComponentsWithStats(big|k); keep=np.unique(l2[k>0]); keep=keep[keep>0]; df*=cv2.dilate(np.isin(l2,keep).astype(np.uint8),np.ones((5,5)))
    q=np.maximum(q*z,df*far); hole=cv2.morphologyEx(np.maximum(q,al),cv2.MORPH_CLOSE,np.ones((71,71))); q=np.where((al>.12)&(al<.85)&(cv2.dilate(k,np.ones((61,61)))>0),np.maximum(q,hole),q).astype(np.float32)
    return np.maximum(a,cv2.resize(q,(1920,1080))),int(k.sum())

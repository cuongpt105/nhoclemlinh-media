import numpy as np,cv2,onnxruntime as ort,glob,os
im=cv2.imread("3D-gia-dinh.jpg"); h,w=im.shape[:2]
f=[x for x in ("model-f6b98070.onnx","model-small.onnx") if os.path.getsize(x)>1e6][0]
s=ort.InferenceSession(f,providers=["CPUExecutionProvider"]); i=s.get_inputs()[0]; print(f,i.shape)
H,W=i.shape[2],i.shape[3]; x=cv2.cvtColor(cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB)/255.
x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype(np.float32)
d=np.squeeze(s.run(None,{i.name:x})[0]); d=cv2.resize(d,(w,h),interpolation=cv2.INTER_CUBIC)
m=cv2.imread("matte.png",0).astype(np.float32)/255
m[720:,:340]=1; m[1040:,:385]=np.maximum(m[1040:,:385],1); m[:345,:113]=0
cv2.fillPoly(m,[np.array([[470,470],[540,330],[600,320],[720,400],[750,560],[640,650],[540,600]])],1.0); 
g=m>.5; lo,hi=np.percentile(d[g],[2,98]); d=((d-lo)/(hi-lo)).clip(0,1)
# lap sau ra ngoai vien de khong keo dan
o=d.copy(); o[~(m>.9)]=0; k=(m>.9).astype(np.float32); a=cv2.GaussianBlur(o,(0,0),14); b=cv2.GaussianBlur(k,(0,0),14); d=np.where(m>.9,d,a/np.maximum(b,1e-3)); d=cv2.GaussianBlur(d.astype(np.float32),(0,0),4)
np.save("sau.npy",d.clip(0,1)); m=np.clip((m-.12)/.76,0,1); cv2.imwrite("gd.png",np.dstack([im,(m*255).astype(np.uint8)]))
c=(im*m[...,None]+np.array((0,200,0))*(1-m[...,None])).astype(np.uint8)
cv2.imwrite("xem.jpg",cv2.resize(np.hstack([c,cv2.applyColorMap((d.clip(0,1)*255).astype(np.uint8),cv2.COLORMAP_INFERNO)]),None,fx=.6,fy=.6))

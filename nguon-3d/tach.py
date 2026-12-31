import numpy as np, cv2, onnxruntime as ort, os
im=cv2.imread("3D-gia-dinh.jpg"); h,w=im.shape[:2]
s=ort.InferenceSession(os.path.expanduser("~/.u2net/isnet-general-use.onnx"),providers=["CPUExecutionProvider"])
x=cv2.resize(cv2.cvtColor(im,cv2.COLOR_BGR2RGB),(1024,1024),interpolation=cv2.INTER_AREA).astype(np.float32)
x=(x/x.max()-0.5).transpose(2,0,1)[None]
m=s.run(None,{s.get_inputs()[0].name:x.astype(np.float32)})[0][0,0]
m=(m-m.min())/(m.max()-m.min())
m=cv2.resize(m,(w,h),interpolation=cv2.INTER_CUBIC).clip(0,1)
cv2.imwrite("matte.png",(m*255).astype(np.uint8))
a=m[...,None]; g=np.full_like(im,(0,200,0))
bg=cv2.imread("3D-nen-ban-cong.jpg")
c1=(im*a+g*(1-a)); c2=(im*a+bg*(1-a))
cv2.imwrite("xem.jpg",cv2.resize(np.hstack([c1,c2]).astype(np.uint8),None,fx=.7,fy=.7))

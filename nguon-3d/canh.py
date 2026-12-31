import bpy,sys,math,numpy as np,os,time,random
from mathutils import Vector
A,B,W,H,SPP=[int(x) for x in sys.argv[1:6]]; FPS=24; DUR=12.0
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; P=os.path.abspath
def link(o): s.collection.objects.link(o); return o
def mat_anh(name,f,alpha):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; n.clear()
    t=n.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(P(f)); t.interpolation='Cubic'; t.extension='EXTEND'
    tint=n.new('ShaderNodeMix'); tint.data_type='RGBA'; tint.blend_type='MULTIPLY'; tint.inputs[0].default_value=1
    r=[i for i in tint.inputs if i.type=='RGBA']; l.new(t.outputs[0],r[0]); r[1].default_value=(1,1,1,1)
    e=n.new('ShaderNodeEmission'); l.new([o for o in tint.outputs if o.type=='RGBA'][0],e.inputs[0]); out=n.new('ShaderNodeOutputMaterial')
    if alpha:
        tr=n.new('ShaderNodeBsdfTransparent'); mx=n.new('ShaderNodeMixShader'); l.new(t.outputs[1],mx.inputs[0]); l.new(tr.outputs[0],mx.inputs[1]); l.new(e.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],out.inputs[0])
    else: l.new(e.outputs[0],out.inputs[0])
    m.cycles.emission_sampling='NONE'; return m,r[1]
def luoi(name,nx,ny,w,h,m):
    u,v=np.meshgrid(np.linspace(0,1,nx),np.linspace(0,1,ny)); V=np.stack([(u-.5)*w,0*u,(1-v)*h],-1).reshape(-1,3)
    i=np.arange(nx*ny).reshape(ny,nx); F=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4)
    me=bpy.data.meshes.new(name); me.from_pydata(V.tolist(),[],F.tolist()); uv=me.uv_layers.new(); li=np.zeros(len(me.loops),int); me.loops.foreach_get('vertex_index',li); uv.data.foreach_set('uv',np.stack([u.ravel(),1-v.ravel()],1)[li].ravel()); me.materials.append(m)
    return link(bpy.data.objects.new(name,me)),V,u.ravel(),v.ravel()
HH=4.18; WW=HH*941/1672; D=8.3; YB=6.0
mf,tint_f=mat_anh('gd','gd.png',True); mb,tint_b=mat_anh('nen','3D-nen-ban-cong.jpg',False)
fam,V0,U,Vv=luoi('gia_dinh',189,335,WW,HH,mf)
dep=np.load('sau.npy'); ih,iw=dep.shape; px=U*(iw-1); py=Vv*(ih-1); dz=dep[py.astype(int),px.astype(int)]
KB=(D+YB)/D*1.27; bg,_,_,_=luoi('nen',2,2,WW*KB,HH*KB,mb); ZC=HH/2; bg.location=(0,YB,ZC-HH*KB/2)
mt,tint_t=mat_anh('truoc','truoc.png',True); KT=KB*(D+YB-.15)/(D+YB); fg,_,_,_=luoi('truoc',2,2,WW*KT,HH*KT,mt); fg.location=(0,YB-.15,ZC-HH*KT/2)
bg.location.x=fg.location.x=-.10
# ---- cu dong tren hinh goc (toa do pixel cua anh)
MAT={'ba':[(300,340,46,24),(411,325,34,22)],'me':[(585,489,50,27),(696,464,36,24)],'hai':[(256,777,44,28),(366,758,34,27)],'ut':[(517,966,44,36),(632,938,36,33)]}
CO={'ba':((330,540),(300,320),205),'me':((620,655),(620,470),175),'hai':((290,925),(245,745),180),'ut':((540,1140),(530,970),185)}
CHOP={'ba':[-9],'me':[-9],'hai':[-9],'ut':[-9]}
PH={'ba':0,'me':1.3,'hai':2.4,'ut':3.6}
sm=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
def dong(t):
    x,y=px.copy(),py.copy(); 
    for k,es in MAT.items():       # chop mat: ep mi xuong
        c=max([math.exp(-((t-q)/.055)**4) for q in CHOP[k]])
        if c>.02:
            for cx,cy,rx,ry in es:
                wx=1-sm((np.abs(px-cx)/rx-1.0)/.28); d=py-(cy+ry*.45); a=np.abs(d); lim=ry*1.55
                tar=np.where(a<lim,a*.10,np.where(a<lim*1.9,lim*.10+(a-lim)*(lim*1.8)/(lim*.9),a)); y+=c*wx*(np.sign(d)*tar-d)
    # ut cuoi: ha ham
    l=max(0,math.sin(2*math.pi*2.2*t))*(.5+.5*math.sin(t*1.1)); w=np.exp(-(((px-600)/75)**2+((py-1055)/48)**2)); y+=w*l*9
    # ut chi tay
    a=math.radians(3.6*math.sin(2*math.pi*1.05*t)); w=1-sm((np.hypot(px-815,py-945)-95)/110); dx,dy=x-715,y-1110; x+=w*(dx*math.cos(a)-dy*math.sin(a)-dx); y+=w*(dx*math.sin(a)+dy*math.cos(a)-dy)
    for k,((ax,ay),(cx,cy),r) in CO.items():
        a=math.radians((1.5 if k!='ut' else 2.2)*math.sin(2*math.pi*(.33 if k!='ut' else .55)*t+PH[k])); w=1-sm((np.hypot(px-cx,(py-cy)*.9)-r*.72)/(r*.75)); dx,dy=x-ax,y-ay
        x+=w*(dx*math.cos(a)-dy*math.sin(a)-dx); y+=w*(dx*math.sin(a)+dy*math.cos(a)-dy)
    w=np.exp(-(((px-560)/330)**2+((py-1250)/420)**2)); y-=w*13*abs(math.sin(2*math.pi*1.05*t))*(t>2.6)   # ut nhun
    y+=3.5*np.sin(2*math.pi*.27*t+px/500)*(1-Vv)
    V=np.empty((len(x),3),np.float32); V[:,0]=(x/(iw-1)-.5)*WW; V[:,1]=-.85*dz+.25; V[:,2]=(1-y/(ih-1))*HH; return V
# ---- phao hoa 3D
VANG,HONG,XANH,TRANG,CAM=(1,.62,.16),(1,.12,.32),(.2,.75,1),(1,.9,.7),(1,.36,.08)
YF=5.8; KF=(D+YF)/D
def fp(pxl,pyl): return np.array([(pxl-470)/400*KF,YF,ZC+((1672-pyl)/400-ZC)*KF])
NO=[(-.15,560,170,1.05,VANG),(.75,850,190,.85,HONG),(1.55,330,260,.8,XANH),(2.5,640,130,.9,HONG),(3.2,860,210,1.0,VANG),(4.0,590,120,.95,TRANG),(4.7,820,260,.8,HONG),(5.3,650,90,1.05,VANG),(6.1,870,170,.9,XANH),(6.8,600,150,.9,CAM),(7.5,820,120,1.05,VANG),
    (8.3,250,170,.9,HONG),(8.55,720,150,1.1,VANG),(9.0,470,110,1.0,XANH),(9.3,880,330,.8,CAM),(9.7,170,300,.8,VANG),(10.0,620,260,1.0,HONG),(10.4,350,150,1.1,VANG),(10.8,820,170,1.05,TRANG),(11.2,520,330,.9,HONG)]
OCT=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],float); OF0=np.array([(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)])
OF=OF0
mp=bpy.data.materials.new('phao'); mp.use_nodes=True; n=mp.node_tree.nodes; n.clear(); at=n.new('ShaderNodeAttribute'); at.attribute_name='mau'; em=n.new('ShaderNodeEmission'); em.inputs[1].default_value=1; ou=n.new('ShaderNodeOutputMaterial'); mp.node_tree.links.new(at.outputs[0],em.inputs[0]); mp.node_tree.links.new(em.outputs[0],ou.inputs[0]); mp.cycles.emission_sampling='NONE'
ph=link(bpy.data.objects.new('phao',bpy.data.meshes.new('p0')))
def huong(i,N=110):
    k=np.arange(N)+.5; f=np.arccos(1-2*k/N); g=math.pi*(1+5**.5)*k+i; return np.stack([np.sin(f)*np.cos(g),np.sin(f)*np.sin(g)*.5,np.cos(f)],1)
def phao(t):
    C=[];R=[];K=[];E=[];fl=np.zeros(3)
    for i,(t0,x,y,r,c) in enumerate(NO):
        u=t-t0; o=fp(x,y); c=np.array(c)
        if -.55<u<0:
            for j in range(12):
                q=u-j*.022
                if q>-.55: C.append(o+np.array([.05*math.sin(q*30),0,-(q/.55)**2*2.6])); E.append(np.array([0,0,-.06])); R.append(.020*(1-j/13)); K.append(np.array(TRANG)*2.0*(1-j/13))
        if 0<=u<2.0:
            Hh=huong(i); fade=max(0,1-(u/2.0)**2.2); fl+=c*math.exp(-u*2.6)
            for j in range(13):
                q=u-j*.045*(1+u*.5)
                if q<=0: continue
                rr=r*KF*(1-math.exp(-3.0*q)); p=o+Hh*rr+np.array([0,0,-.24*q*q]); q2=max(0,q-.045*(1+u*.5)); p2=o+Hh*r*KF*(1-math.exp(-3.0*q2))+np.array([0,0,-.24*q2*q2]); E+=list((p2-p)*.62); b=(1-j/13)**.8*fade; tw=1 if u<1 else (np.sin(np.arange(len(Hh))*7.1+t*40)>-.3)
                C+=list(p); R+=list(np.full(len(p),.0165*(.3+.7*b))*tw*(b>.03)); col=c*(1-.5*(j==0))+np.array(TRANG)*.5*(j==0); K+=[col*(.35+1.5*b)]*len(p)
    me=bpy.data.meshes.new('p'); old=ph.data
    if C:
        C=np.array(C);R=np.array(R)[:,None,None];K=np.array(K); E=np.array(E)[:,None]; V=(C[:,None]+OCT[None]*R*np.array((1,1,1))+E*np.array([0,0,0,0,0,1.])[None,:,None]*(R>0)).reshape(-1,3); F=(OF[None]+np.arange(len(C))[:,None,None]*6).reshape(-1,3)
        me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype(np.float32).ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.astype(np.int32).ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,3,dtype=np.int32)); me.update(calc_edges=True)
        a=me.color_attributes.new('mau','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.c_[np.repeat(K,6,0),np.ones(len(V))].astype(np.float32).ravel())
    me.materials.append(mp); ph.data=me; bpy.data.meshes.remove(old); return fl
cam=bpy.data.cameras.new('c'); cam.sensor_fit='VERTICAL'; cam.sensor_height=36; cam.lens=36*D/HH; co=link(bpy.data.objects.new('c',cam)); s.camera=co
s.render.engine='CYCLES'; c=s.cycles; c.samples=SPP; c.use_denoising=False; c.use_adaptive_sampling=False; c.max_bounces=1; c.transparent_max_bounces=6; c.pixel_filter_type='BLACKMAN_HARRIS'
s.render.resolution_x=W; s.render.resolution_y=H; s.render.use_persistent_data=True; s.view_settings.view_transform='Standard'; s.render.image_settings.file_format='JPEG'; s.render.image_settings.quality=96
ez=lambda a,b,t:float(sm((t-a)/(b-a)))
def dat(f):
    t=f/FPS; V=dong(t); fam.data.vertices.foreach_set('co',V.ravel()); fam.data.update()
    u=t-1.5; z=-4.6 if u<0 else -4.6*math.exp(-5.6*u)*(1+5.6*u)-.10
    fam.location=(0,0,z-.62*ez(8.0,9.0,t)); fam.scale=(1,)*3
    fl=phao(t); g=1+np.array(fl)*np.array((.20,.17,.26)); tint_f.default_value=(*g,1); g2=1+np.array(fl)*.22; tint_b.default_value=(*g2,1); tint_t.default_value=(*g2,1)
    q=ez(1.5,8,t); x=.55*math.sin(2*math.pi*(t-2.2)/8.5)*ez(1.8,3.2,t)*(1-ez(9.5,11.5,t)*.6); d=D-1.25*ez(2.6,6.5,t)+1.25*ez(7.6,9.2,t)-.35*(1-ez(0,2,t))
    tz=ZC+.10*ez(2.6,6.5,t)-.10*ez(7.6,9.2,t)
    co.location=(x,-d,tz+.10*math.sin(t*.7)); co.rotation_euler=(Vector((x*.10,.2,tz))-co.location).to_track_quat('-Z','Y').to_euler()
if __name__=='__main__':
    L=range(A,B) if len(sys.argv)<7 else [int(x) for x in sys.argv[6].split(',')]
    for f in L:
        t=time.time(); dat(f); s.render.filepath=P(f'kh/{f:04d}.jpg'); bpy.ops.render.render(write_still=True); print('KH',f,round(time.time()-t,2),flush=True)

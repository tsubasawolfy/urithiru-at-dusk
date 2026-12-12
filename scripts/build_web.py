"""Build the interactive Urithiru exterior using the full release model.
Blender 5.2.1 includes NumPy. Run in a new background process; never save
the working scene. Choose a new .glb path with a writable parent directory.

blender --background Urithiru_V14.blend --disable-autoexec --python-exit-code 1 --python build_web.py -- ./Urithiru_V14_Web.glb

This model uses the ten interpreted tier footprints in metres. Geometry and
materials are simplified for a browser. The two ridges are decimated in memory
and the original .blend is never saved. The GLB contains no cameras, animation,
scripts, external images, file paths, or personal metadata.
"""
import bpy
import json
import math
import struct
import sys
import numpy as np
from collections import defaultdict
from pathlib import Path

def destination():
    args = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
    if len(args)!=1 or Path(args[0]).suffix.lower()!='.glb':
        raise ValueError('Specify exactly one output .glb path after --')
    dst=Path(args[0]).resolve()
    if dst.exists():
        raise FileExistsError('Choose a new path to preserve the existing GLB')
    if not dst.parent.is_dir():
        raise NotADirectoryError(dst.parent)
    if 'V04 | Eastern ridge | North' not in bpy.context.scene.objects or 'V12 | Evening lights 10' not in bpy.context.scene.objects:
        raise ValueError('Open the V14 release model first')
    return dst

OUTPUT=destination()
RADII=[380.,330.,240.,195.,165.,138.,118.,98.,82.,60.]
NEW_SHIFTS=[95.,90.,80.,74.,68.,62.,58.,54.,51.,60*math.cos(math.pi/5)]

materials={
'Ivory limestone':(.04,.69,[0,0,0]),
'Polished brass':(.58,.35,[.033,.016,.003]),
'Blue schist glass':(.32,.24,[.016,.044,.061]),
'Twilight window':(.23,.18,[.017,.176,.356]),
'Window light':(.11,.37,[.94,.43,.105]),
'Blue lanterns':(.15,.34,[.135,.63,.95]),
'Gallery':(.03,.77,[.044,.03,.019]),
'Highland quartzite':(.03,.85,[0,0,0]),
'Water':(.13,.24,[.025,.106,.154]),
'Foliage':(0.,.81,[.015,.016,.001]),
'Cloth':(0.,.78,[.01,.01,.01])}
R=defaultdict(lambda:defaultdict(list))
def send(name,material,v,t,c,smooth=False):
    if not len(t):return
    v=np.asarray(v,np.float32);t=np.asarray(t,np.int32)
    p=v[t]
    n=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0])
    dist=np.linalg.norm(n,axis=1)
    good=dist>1.e-6
    n=n[good];t=t[good]
    if not len(t):return
    if smooth:
        vv=np.zeros_like(v)
        for k in range(3):np.add.at(vv,t[:,k],n)
        length=np.linalg.norm(vv,axis=1)
        vv[length<1e-8]=[0,0,1]
        vv/=np.linalg.norm(vv,axis=1)[:,None]
        n=vv[t]
    else:
        n=n/dist[good,None]
        n=np.broadcast_to(n[:,None,:],(len(t),3,3))
    c=np.asarray(c,dtype=np.float32)
    if c.ndim==1:c=np.broadcast_to(c,(len(t),3,3))
    elif len(c)==len(v):c=c[t]
    else:raise ValueError((len(c),len(v)))
    R[name][material].append((v[t],n,c))
def bake(a,b,c):
    a=a.reshape(-1,3)[:,[0,2,1]].astype('<f4')
    b=b.reshape(-1,3)[:,[0,2,1]].astype('<f4')
    a[:,2]*=-1;b[:,2]*=-1
    c=np.rint(np.clip(c.reshape(-1,3),0,1)*255).astype('u1')
    c=np.concatenate([c,np.full((len(c),1),255,'u1')],axis=1)
    # Combine coplanar triangles and repeated corners, preserving hard edges.
    key=np.empty((len(a),7),np.int32)
    key[:,:3]=np.rint(a*10000)
    key[:,3:6]=np.rint(b*650)
    key[:,6]=np.ascontiguousarray(c).view(np.int32).ravel()
    _,index,t=np.unique(key.view('V28').ravel(),return_index=True,return_inverse=True)
    t=t.reshape(-1,3)
    ok=(t!=np.roll(t,-1,axis=1)).all(axis=1)
    return a[index],b[index],c[index],t[ok].ravel().astype('<u4')
def write():
    gl={'asset':{'version':'2.0','generator':'Urithiru | Web edition','copyright':'Unofficial, non-commercial fan interpretation'},
        'scene':0,'scenes':[{'name':'Urithiru','nodes':[]}],'nodes':[],'meshes':[],'materials':[],'accessors':[],'bufferViews':[]}
    buf=bytearray()
    for m,(metal,rough,emission) in materials.items():
        gl['materials'].append({'name':m,'doubleSided':True,'pbrMetallicRoughness':{'baseColorFactor':[1,1,1,1],'metallicFactor':metal,'roughnessFactor':rough},'emissiveFactor':emission})
    def arr(x,kind):
        mode='SCALAR' if kind=='INDEX' else 'VEC4' if kind=='COLOR_0' else 'VEC3'
        count=len(x)
        typeid={'SCALAR':5125,'VEC4':5121,'VEC3':5126}[mode]
        target=34963 if kind=='INDEX' else 34962
        assert np.isfinite(x).all()
        assert len(buf)%4==0
        ac=dict(bufferView=len(gl['bufferViews']),count=count,type=mode,componentType=typeid)
        if kind=='POSITION':ac.update(min=x.min(axis=0).tolist(),max=x.max(axis=0).tolist())
        if kind=='COLOR_0':ac.update(normalized=True)
        gl['bufferViews'].append(dict(buffer=0,byteOffset=len(buf),byteLength=x.nbytes,target=target))
        gl['accessors'].append(ac)
        buf.extend(x.tobytes(order='C'))
        return len(gl['accessors'])-1
    stats={}
    for key,parts in R.items():
        print(key,flush=True)
        prim=[];vsum=tsum=0
        for mat,partslist in parts.items():
            if not partslist:continue
            a,b,c,i=bake(*(np.concatenate(g) for g in zip(*partslist)))
            assert i.max()<len(a) and i.size%3==0
            assert np.abs(np.linalg.norm(b,axis=1)-1.).max()<1.e-4
            vsum+=len(a);tsum+=len(i)//3
            prim.append(dict(attributes={'POSITION':arr(a,'POSITION'),'NORMAL':arr(b,'NORMAL'),'COLOR_0':arr(c,'COLOR_0')},indices=arr(i,'INDEX'),material=list(materials).index(mat),mode=4))
        gl['scenes'][0]['nodes'].append(len(gl['nodes']))
        gl['nodes'].append({'name':key,'mesh':len(gl['meshes'])})
        gl['meshes'].append({'name':key,'primitives':prim})
        stats[key]=dict(triangles=tsum,vertices=vsum,calls=len(prim))
    gl['buffers']=[dict(byteLength=len(buf))]
    doc=json.dumps(gl,separators=(',',':')).encode('utf-8')
    doc+=b' '*((-len(doc))%4)
    out=OUTPUT
    with out.open('xb') as f:
        f.write(struct.pack('<4sIIII',b'glTF',2,28+len(doc)+len(buf),len(doc),0x4e4f534a))
        f.write(doc);f.write(struct.pack('<II',len(buf),0x004e4942));f.write(buf)
    s={k:sum(v[k] for v in stats.values()) for k in ('triangles','vertices','calls')}
    s.update(bytes=out.stat().st_size,groups=stats)
    print(json.dumps(s,indent=2))



def small_ridge(s):
 ob=bpy.context.scene.objects['V04 | Eastern ridge | '+s]
 mod=ob.modifiers.new('Cut smaller triangles','DECIMATE')
 mod.decimate_type='COLLAPSE'
 mod.ratio=.095
 mod.use_collapse_triangulate=True
 d=bpy.context.evaluated_depsgraph_get()
 mesh=ob.evaluated_get(d).data
 v=np.empty((len(mesh.vertices),3),'f')
 mesh.vertices.foreach_get('co',v.ravel())
 f=np.empty((len(mesh.loop_triangles),3),'i')
 mesh.loop_triangles.foreach_get('vertices',f.ravel())
 a=np.asarray(ob.matrix_world)
 v=v@a[:3,:3].T+a[:3,3]
 ob.modifiers.remove(mod)
 return v,f

s=bpy.context.scene
H=82.296
STONE='Ivory limestone'
GLASS='Blue schist glass'
BRASS='Polished brass'
GLOW='Window light'
BLUE='Blue lanterns'
QUARTZ='Highland quartzite'
ROOM='Gallery'
FARM='Foliage'
A='Terraced tower'
B='Western portico and avenue'
C='East window and twin wings'
D1='Ceremonial square'
E='Garden terraces'
F='Oathgates'
G='Mountain pass'
def palette(m):
    if m is None:return STONE,[.54,.44,.32]
    tag=m.name
    c=np.array(m.diffuse_color[:3])
    if 'stone strata' in tag:return STONE,[.48,.423,.33]
    if 'Carved stone edges' in tag:return STONE,[.67,.584,.45]
    if 'Sky reflection' in tag or 'Blue grey glass' in tag:return 'Twilight window',[.035,.26,.48]
    if any(z in tag for z in ['schist glass','recessed bays','window recess','glazing']):return GLASS,[.034,.083,.124]
    if any(z in tag for z in ['Opal','opal','Aquamarine','Gemstone','gemstones','crystal','Market | Light']):return BLUE,[.16,.55,.95]
    if any(z in tag for z in ['Lamplit','Amber']):return GLOW,[.96,.46,.119]
    if 'water' in tag:return 'Water',[.03,.23,.278]
    if 'Paving | Ashlar' in tag or 'Plaza paving' in tag:return STONE,[.365,.318,.27]
    if 'Ridge stone' in tag or 'Storm-cut' in tag:return QUARTZ,[.12,.159,.208]
    if 'Interior ochre' in tag:return ROOM,[.35,.235,.165]
    if 'Atrium' in tag:return ROOM,[.57,.39,.22]
    if 'inlay.001' in tag:return BRASS,[.72,.409,.109]
    if any(z in tag.lower() for z in ['bronze','electrum','brass','gilt','gold leaf']):return BRASS,np.minimum(c*1.15,1)
    if 'Market |' in tag:return 'Cloth',c
    if 'Fields |' in tag:return FARM,c
    if 'Planting' in tag:return FARM,[.091,.11,.034]
    return STONE,c
def plate(group,mt,c,q):
    q=np.asarray(q).reshape(-1,3)
    f=np.arange(len(q)).reshape(-1,4)[:,[0,1,2,0,2,3]].reshape(-1,3)
    send(group,mt,q,f,c)
def box(group,mt,c,x0,x1,y0,y1,z0,z1):
    x0,x1=sorted((x0,x1));y0,y1=sorted((y0,y1));z0,z1=sorted((z0,z1))
    v=np.array([[x0,y0,z0],[x1,y0,z0],[x1,y1,z0],[x0,y1,z0],[x0,y0,z1],[x1,y0,z1],[x1,y1,z1],[x0,y1,z1]])
    q=[[0,3,2,1],[4,5,6,7]]+[[i,(i+1)%4,(i+1)%4+4,i+4] for i in range(4)]
    plate(group,mt,c,v[q])
def shell():
    # Match the clipped, eccentric ten profiles. Maintain the real western cut
    # and both east window tiers. Keep the tower exterior free of inner rooms.
    for i,(r,c) in enumerate(zip(RADII,NEW_SHIFTS)):
        r-=.18
        lim=math.acos(-c/r)
        gap=math.asin(10.2/r) if i==0 else 0.
        for sign in [-1,1]:
            az=np.linspace(gap,lim,180)*sign
            if sign==-1:az=az[::-1]
            x=-c-r*np.cos(az); y=r*np.sin(az)
            base=i*H
            trim=np.array([.438,.384,.308])
            for z,top,l in [(0,3.3,.87),(3.3,17.6,1.02),(17.6,35.6,1.0),(35.6,59.9,1.035),(59.9,77.9,.985),(77.9,H,.88)]:
                low=np.column_stack((x,y,x*0+base+z))
                high=np.column_stack((x,y,x*0+base+top))
                q=np.stack((low[:-1],high[:-1],high[1:],low[1:]),axis=1)
                plate(A,STONE,trim*l,q)
                ey=math.sqrt(r*r-c*c)
                start=26. if i!=9 else 13.5
                y0,y1=sorted([sign*start,sign*ey])
                plate(C,STONE,trim*l,[[0,y0,base+z],[0,y1,base+z],[0,y1,base+top],[0,y0,base+top]])
        if i==0:
            box(A,STONE,trim,-474.65,-473.5,-10.3,10.3,36.5,H)
    # Stylised recessed colonnade, behind the real western portico. Keep the flat bridges.
    box(B,ROOM,[.205,.15,.115],-474.9,-3.7,-14.05,14.05,-.07,.35)
    for k in [-1,1]:
        box(B,ROOM,[.18,.14,.115],-472.1,-2,13.4*k,14.4*k,.3,82.3)
        for i in range(1,18):
            z=i*4.572
            box(B,ROOM,[.28,.242,.187],-472.2,-1.1,12.96*k,13.61*k,z,z+.42)
        for x in np.arange(-466,-9,8.5):
            box(B,ROOM,[.243,.183,.124],x-.25,x+.25,12.31*k,13.5*k,.3,82.3)
            box(B,BRASS,[.45,.228,.065],x-.15,x+.15,9.4*k,9.67*k,.34,2.5)
            box(B,GLOW,[1,.58,.17],x-.295,x+.295,9.2*k,9.8*k,2.5,3.37)
    box(B,ROOM,[.15,.16,.173],-473,-1.5,-14,14,82.21,82.4)
    for x in np.arange(-461,-10,12):box(B,BLUE,[.024,.154,.234],x,x+6.4,-2.14,2.14,82.06,82.18)
def ridge():
    for side in ('North','South'):
        v,f=small_ridge(side)
        x,y,z=v.T
        wave=np.sin(z*.16+x*.035+y*.016)+.73*np.cos(z*.39+y*.08)+.41*np.cos(x*.7+z*.46+y*.43)
        lift=.65+.43*np.clip(z/665,0,1)+.085*wave
        c=lift[:,None]*np.array([.125,.175,.224])
        send(G,QUARTZ,v,f,c,smooth=True)
def source(ob):
    mesh=ob.data
    if ob.type!='MESH':
        mesh=ob.evaluated_get(dg).to_mesh()
    v=np.empty((len(mesh.vertices),3),'f')
    mesh.vertices.foreach_get('co',v.ravel())
    t=np.empty((len(mesh.loop_triangles),3),'i')
    mesh.loop_triangles.foreach_get('vertices',t.ravel())
    mi=np.empty(len(t),'i')
    mesh.loop_triangles.foreach_get('material_index',mi)
    if ob.type!='MESH':ob.evaluated_get(dg).to_mesh_clear()
    return v,t,mi
cache={}
def geom(ob):
    if ob.data.users>1:
        if ob.data.name not in cache:cache[ob.data.name]=source(ob)
        v,t,mi=cache[ob.data.name]
    else:v,t,mi=source(ob)
    a=np.asarray(ob.matrix_world)
    v=v@a[:3,:3].T+a[:3,3]
    if np.linalg.det(a[:3,:3])<0:t=t[:,::-1]
    return v,t,mi
def domes(v):
    # Replicate crown footprint and height of each control structure with fewer ribs.
    x,y=np.mean(v,axis=0)[:2]
    for j in (0,1):
        count=40
        phi=np.linspace(0,math.tau,count+1)
        zz,rr=(np.array([[8.42,9.2],[8.74,9.6],[9.1,8.66],[10.09,6.62],[11.06,2.04],[11.23,.32]]) if j==0 else np.array([[3.3,9.22],[3.6,9.55],[4.,9.23],[4.31,9.02]])).T
        vs=np.stack([np.stack([x+np.cos(phi)*r,y+np.sin(phi)*r,np.full_like(phi,z)],axis=-1) for z,r in zip(zz,rr)])
        q=np.stack([vs[:-1,:-1],vs[:-1,1:],vs[1:,1:],vs[1:,:-1]],axis=2)
        if j==0:
            plate(F,BRASS,[.68,.48,.226],q[:1])
            for i in range(2):plate(F,STONE,[[.56,.45,.29],[.74,.637,.407]][i],q[1:,np.arange(count)//4%2==i])
        else:plate(F,STONE,[.58,.435,.25],q)
def choose(c,n):
    if c.startswith('V04'):
        if c.startswith('V04 | Floor '):return B if 'flat bridge' in n and 'balustrades' not in n else None
        k=c.split(' | ')[1]
        if k in ('01','09','16'):return
        if k=='08':return F if 'inlay' not in n and not 'coping' in n and not 'handrails' in n else None
        if k=='17':return F if any(a in n for a in ['Hollow circular','Curved stone above','Small crown finial','Deep carved entrance arch']) else None
        if k=='07':return D1
        if k in ('03','18','19'):return E if 'balcony guards' not in n else None
        return A
    if c.startswith('V09'):return A
    if c.startswith('V11'):
        if 'West' in c:return B
        if 'Supports' in c:return D1
        if 'Inlays' in c:return C
        if any(a in n for a in ('Bronze return','144-storey','Chiselled','Limestone sills','Tier cornice inlay','Wing paving rings','Braided jambs','Gilded beads')):return
        return C
    if c.startswith('V12'):
        if 'Fields' in c:return E if 'Leaf clusters' not in n else None
        if 'Pavilions' in c:return E
        if 'Market' in c and 'Citizens' not in c:return D1
        if 'Plaza' in c and 'Citizens' not in c and 'Light and transport' not in c:return D1
        if 'Stone lace' in c:return A
        return
    if c.startswith('V13'):
        if 'Scree' not in n:return G
def material_filter(o,g,v,t,mi):
    n=o.name
    a,b,d=(v[t[:,k]] for k in range(3))
    normals=np.cross(b-a,d-a)
    area=np.linalg.norm(normals,axis=1)*.5
    up=normals[:,2]/np.maximum(1e-9,area*2)
    ctr=(a+b+d)/3
    inside=np.ones(len(t),bool)
    if 'V04 | Oathgate ' in n and 'Small crown finial' in n:domes(v)
    # Preserve all charted window lights, traceries and major courses as face relief.
    if 'Tracery ' in n or 'Pilasters and dentils' in n or 'Evening lights' in n:
        i=int(n.split()[-1])-1
        radial=ctr[:,:2].copy();radial[:,0]+=NEW_SHIFTS[i]
        dot=np.einsum('ij,ij->i',normals[:,:2],radial)/(np.maximum(1e-9,area*2)*np.linalg.norm(radial,axis=1))
        inside=dot>.69
        if 'Evening' in n:inside&=mi>=6
        if 'Tracery' in n:inside&=(area>.106)|(mi==5)
        if 'Pilasters' in n:inside&=(area>.23)|(mi==5)
    if 'Wind hall' in n or 'Cloister' in n or 'Garden lodge' in n or 'Belvedere' in n or 'Stair porch' in n:
        inside=(area>.16)&(mi!=2)&(mi!=3)
        inside|=(mi==4)|(mi==5)
    if 'Plaza | Stall' in n:
        inside=((area>.57)&(mi<=2))|((mi>=5)&(ctr[:,2]>2.5)&(area>.077))
    if 'Plaza' in n and any(k in n for k in ('Tenfold','Outer mosaic','Processional','pavers')):
        inside=up>.81
        v=v.copy()
        if 'Outer mosaic' in n:v[:,2]=3.05+5*(v[:,2]-3.05)
        elif 'pavers' in n:v[:,2]=.042+4*v[:,2]
        else:v[:,2]=.11+6*v[:,2]
    if ' | Fields' in n:
        if 'Rills' in n:inside=up>.6
        elif 'Contour crops' in n:
            # simplify each crop row as linked three-point strips
            s=t.reshape(-1,4,3)
            starts=np.min(s,axis=(1,2))
            first=np.nonzero(np.diff(starts,prepend=-10)!=3)[0]
            end=np.r_[first[1:],len(s)]
            j,k,parts=[],[],[]
            for a,b in zip(first,end):
                step=3 if b-a>=15 else 2
                begin=np.arange(a,b,step)
                j.extend(starts[begin])
                k.extend(starts[np.minimum(begin+step,b)-1]+3)
                parts.extend(mi[begin*4])
            j=np.array(j);k=np.array(k)
            t=np.stack([j,k,k+1,j,k+1,j+1,j+1,k+1,k+2,j+1,k+2,j+2],axis=1).reshape(-1,3)
            mi=np.repeat(parts,4)
            assert t.max()<len(v)
            inside=np.ones(len(t),bool)
    if g==G:inside=area>(7 if 'Seam' not in n else 22)
    if 'West | 04' in n:inside=area>.053
    if 'West | 05' in n:inside=area>.027
    if 'East |' in n or 'Forked shafts' in n:inside=area>.015
    if 'gate access' in n and ' | Stair ' in n:inside=up>=0
    if 'V04 | Garden' in n:
        v=v.copy();v[:,2]-=.004
    if 'Tower | foundation' in n:
        v=v.copy()
        v[:,2]-=.042
    if 'Small arched facade recesses' in n:
        # Share vertex normals across the small arches on the wing.
        for idx in np.unique(mi):
            sub=t[mi==idx]
            send(g,GLASS,v,sub,[.019,.056,.073],smooth=True)
        return
    t=t[inside];mi=mi[inside]
    for idx in np.unique(mi):
        a=o.material_slots[int(idx)].material if idx<len(o.material_slots) else None
        mt,c=palette(a)
        if g==G:mt=QUARTZ;c=[.12,.159,.199] if 'Bedding' in n else [.095,.127,.153]
        if 'Outer mosaic' in n and 'Brass' in a.name:c=[.77,.465,.115]
        if 'Evening lights' in n:c=np.minimum(1,np.asarray(c)*1.13)
        if 'glazing' in n and mt=='Twilight window':
            z=v[:,2]
            c=(.42+.58*(z/811)**.81)[:,None]*c
        if mt==STONE and 'V04 | Garden' in n:c=[.129,.139,.08]
        sub=t[mi==idx]
        send(g,mt,v,sub,c,smooth=bool(g==G or 'Contour crops' in n or 'Rills' in n or 'moulding' in n or 'Gate ' in n or 'West | 04' in n or 'Bay frames' in n or 'window mullions' in n or 'Evening lights' in n or 'Plaza | Stall' in n or 'Oathgate ' in n or 'Wind hall' in n or 'Belvedere' in n or 'Garden lodge' in n))
def main():
    shell()
    global dg
    ridge()
    dg=bpy.context.evaluated_depsgraph_get()
    for ob in s.objects:
        if ob.hide_render or ob.type not in ('CURVE','MESH'):continue
        col=ob.users_collection[0].name
        n=ob.name
        group=choose(col,n)
        if group is None:continue
        v,t,mi=geom(ob)
        material_filter(ob,group,v,t,mi)
    write()
main()

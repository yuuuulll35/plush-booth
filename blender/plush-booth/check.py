import json,struct,glob,os,hashlib
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def rd(f):
    d=open(f,'rb').read(); assert struct.unpack('<I',d[8:12])[0]==len(d); n=struct.unpack('<I',d[12:16])[0]; return json.loads(d[20:20+n]),d[28+n:]
tri=lambda j:sum(j['accessors'][p['indices']]['count']//3 for m in j['meshes'] for p in m['primitives'])
B=set(); H=set(); need='pelvis spine neck head shoulder.L upper_arm.L forearm.L hand.L thigh.L shin.L foot.L ear_base.L ear_tip.L'.split(); worst=0
C={}
for f in sorted(glob.glob('characters/*.glb')):
    j,b=rd(f); nm=[j['nodes'][i]['name'] for i in j['skins'][0]['joints']]; B.add(tuple(nm)); assert all(x in nm and x.replace('.L','.R') in nm for x in need)
    n=next(x for x in j['nodes'] if x['name']=='Body'); p=j['meshes'][n['mesh']]['primitives'][0]; h=hashlib.md5()
    for a in ('POSITION','JOINTS_0','WEIGHTS_0'): a=j['accessors'][p['attributes'][a]]; v=j['bufferViews'][a['bufferView']]; h.update(b[v['byteOffset']:v['byteOffset']+v['byteLength']])
    H.add(h.hexdigest())
    names={x['name'] for x in j['nodes']}; assert {'Eyes','Mouth','Body','Head','attach_head','attach_face','attach_neck','attach_hand.L','attach_hand.R'}<=names
    C[f]=tri(j); assert C[f]<=30000,(f,C[f]); print('CK',f,tri(j),[m['name'] for m in j['materials']])
print('CK same bones',len(B)==1,len(nm),'| same body mesh+weights',len(H)==1)
cl={f:tri(rd(f)[0]) for f in glob.glob('clothes/*.glb')}; ok=all(set(x['name'] for x in (rd(f)[0]['nodes'][i] for i in rd(f)[0]['skins'][0]['joints']))<=set(nm) for f in cl); print('CK clothes',cl,'bones subset',ok)
for f in glob.glob('accessories/*.glb'): j,_=rd(f); print('CK',f,tri(j),[x['extras']['attach'] for x in j['nodes'] if 'extras' in x])
j,_=rd('animations.glb'); print('CK anim',[a['name'] for a in j['animations']],{j['nodes'][c['target']['node']]['name'] for a in j['animations'] for c in a['channels']}<=set(nm)|{'PlushBooth_Rig'})

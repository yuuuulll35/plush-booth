const PI=Math.PI,$=id=>document.getElementById(id),V=(x,y,z)=>new THREE.Vector3(x,y,z);
const lum=h=>{const c=new THREE.Color(h);return c.r*.2126+c.g*.7152+c.b*.0722};
const esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const still=matchMedia('(prefers-reduced-motion:reduce)').matches;
const view=$('view'),scene=new THREE.Scene(),cam=new THREE.PerspectiveCamera(18,1,.1,80);
let renderer;
try{renderer=new THREE.WebGLRenderer({canvas:$('cv'),antialias:true,preserveDrawingBuffer:true})}catch(e){window.no3d=true;throw e}
const DPR=Math.min(devicePixelRatio,2);
renderer.shadowMap.enabled=true;renderer.shadowMap.type=THREE.PCFSoftShadowMap;
const rigL=new THREE.Group();scene.add(rigL,new THREE.HemisphereLight('#ffffff','#c6b4ac',2.1));
const key=new THREE.DirectionalLight('#fff7f0',1.7);key.position.set(-1.6,3.6,6);key.castShadow=true;key.shadow.mapSize.set(2048,2048);
Object.assign(key.shadow.camera,{left:-4,right:4,top:4,bottom:-3,near:1,far:20});key.shadow.radius=6;key.shadow.bias=-.0004;key.shadow.normalBias=.02;
const fill=new THREE.DirectionalLight('#f3eeff',.35);fill.position.set(-4,2,3);rigL.add(key,key.target,fill);
function part(geo,m,parent,pos,o={}){const x=new THREE.Mesh(geo,m);if(pos)x.position.set(...pos);if(o.rot)x.rotation.set(...o.rot);if(o.scale)x.scale.set(...o.scale);x.castShadow=o.shadow!==false;x.receiveShadow=true;parent.add(x);return x}
const floor=new THREE.Mesh(new THREE.PlaneGeometry(40,40),new THREE.ShadowMaterial({opacity:.13,depthWrite:false}));floor.rotation.x=-PI/2;floor.receiveShadow=true;scene.add(floor);
/*DOLL*/
/*ICONS*/
const BGS=['#cfe3f4','#f8d3da','#fbe3a4','#cfe8d3','#dcd3f3','#f4f2f0','#e2495c','#34303a'];
const FRAMES=['#ffffff','#1f1a1d','#d93a4e','#f8d3da','#fbe3a4','#cfe3f4','#cfe8d3','#dcd3f3'];
const INKS=['#ffffff','#1f1a1d','#d93a4e','#ff8fa3','#ffb84d','#ffe066','#7ccf96','#6db3f2','#a98bea'],NIBS=[['thin','가늘게',9],['mid','보통',18],['bold','굵게',36],['rub','지우개',64]];
const SHOTS=[['full','전신',{b:-.1,w:1.7,m:.14}],['half','상반신',{b:.2,w:1.3,m:.12}],['face','얼굴',{b:.46,w:1.06,m:.03}]];
const slotOf=a=>ACCS.find(x=>x[0]===a)[2],accOf=a=>ACCS.find(x=>x[0]===a),own=d=>ANIMALS.find(a=>a[0]===d.animal);
const hops=matchMedia('(max-width:559px),(max-width:820px) and (min-height:501px),(max-height:500px)'),slim=matchMedia('(max-width:559px),(max-width:820px) and (min-height:501px)');
const today=()=>{const d=new Date();return[d.getFullYear(),String(d.getMonth()+1).padStart(2,'0'),String(d.getDate()).padStart(2,'0')].join('-')};
const C1='#9fc2ee',C2='#6f83b8';
let pic=null,picOn=false;
const S={n:1,one:false,sel:0,bg:BGS[0],cut:0,
  dolls:[{animal:'cat',top:'tee',color:C1,pattern:'stripe'},{animal:'rabbit',top:'dress',color:'#f7b9c4',acc:['ribbon']},{animal:'bear',top:'hoodie',color:'#f6d68a'},{animal:'hamster',top:'tee',color:'#a9dcb9',color2:'#8a6a5a'}]
    .map(d=>({fur:null,ear:null,eye:null,iris:null,marks:{},markC:{},markS:{},markU:{},move:{},perch:'on',bottom:'shorts',color2:C2,pattern:'plain',outer:'none',color3:'#f6d68a',pattern2:'plain',pattern3:'plain',sock:'none',color4:'#fbf6f1',pattern4:'plain',glove:'none',color5:'#fbf4f0',pattern5:'plain',shoe:'none',color6:'#4b4453',pattern6:'plain',sleeve:'down',patch:'left',coat:false,coatC:'#8f8681',acc:[],accC:{},...d})),
  step:'intro',cuts:[['wave','front','open','open','full'],['chin','tilt','smile','smile','half'],['poke','lean','wink','close','half'],['jump','up','wow','smile','full']].map(([a,b,c,d,s])=>({pose:[a,b,a,b],face:[c,d,d,c],prop:[[],[],[],[]],gaze:['front','front','front','front'],shot:s,yaw:0,pitch:.07,zoom:0,px:0,py:0,photo:null,snap:null})),
  frame:{layout:'tall',color:FRAMES[0],text:'',font:'hand',dateOn:'on',date:today()}};
const HEX=/^#[0-9a-f]{6}$/i;
const used=()=>S.one?S.cuts.slice(0,1):S.cuts,lay=()=>S.one?'one':S.frame.layout;
const cut=()=>S.cuts[S.cut],free={yaw:0,pitch:.07},turn=()=>S.step==='shoot'?cut():free;
let dirty=true,shooting=0,now={x:0,y:.8,d:8,px:0,yaw:0,pitch:.07};

const intro=()=>S.step==='intro',live=()=>[...Array(intro()?3:S.n).keys()],has=(i,k)=>dressed(i).acc.some(a=>k===a||slotOf(a)===k);
let stageCut=null;
const dressed=(i,c=stageCut)=>{const d=S.dolls[i],p=c?.prop?.[i];return p?.length?{...d,acc:d.acc.filter(a=>!p.some(x=>slotOf(x)===slotOf(a))).concat(p)}:d};
const TALL={conehat:.5,rainbowwig:.22,bombwig:.5,bananawig:.34,bunnyband:.45,catband:.4,devilband:.13,halo:.36,heartband:.42,partyhat:.44,sprout:.25,santahat:.3,elfhat:.42,tophat:.36,treestar:.38,bellband:.2,tiara:.16,flowercrown:.12,bridal:.12,officercap:.24,policecap:.24,pilotcap:.24,nursecap:.2,surgcap:.22,firehelmet:.32,sailorhat:.2,deerstalker:.36,gat:.28,ikseon:.5,piratehat:.34,witchhat:.45,jesterhat:.5,vikinghelm:.34,headgoggles:.06,swimcap:.24,antlerband:.45,crown:.15,ribbon:.15,headdress:.15,bonnet:.15,veil:.15},WIDE={lightstick:.3,parasol:.42,foldfan:.4,sword:.4,racket:.34,pompom:.34,lollipop:.3,magnifier:.3,megaphone:.3,wand:.16,vstick:.32,heartstick:.34,cane:.2,bubble:.4};
const HOOD_UP={rabbithood:.5,reindeerhood:.36,unicornhood:.3,sharkhood:.24,cathood:.2,foxhood:.24,wolfhood:.24};
const topOf=i=>{const z=sizeOf(S.dolls[i].animal);return Math.max(z.top,has(i,'head')?z.head+(TALL[dressed(i).acc.find(a=>slotOf(a)==='head')]??.28):0,has(i,'ear')?z.skullY+.06:0,has(i,'hood')?z.skullY+(HOOD_UP[dressed(i).acc.find(a=>slotOf(a)==='hood')]??.12):0,has(i,'balloon')?1.5:0)},wideOf=i=>Math.max(0,sizeOf(S.dolls[i].animal).wide-.58);
let party='',beatT=0;const danceOn=(c,i)=>DANCES.some(o=>o[0]===(c?c.pose[i]:party)),calmPose={y:.12},leap={y:.28};
const poseOf=(c,i)=>danceOn(c,i)?(c?c.pose[i]:party)==='jumpy'?leap:calmPose:POSES.find(o=>o[0]===(c?c.pose[i]:'front'))[2],highOf=(c,i)=>topOf(i)+(poseOf(c,i).y||0),handOf=q=>S.n>1&&q.x<-.05?'L':'R';
function line(c,ids){
  const h=(i,s)=>-Math.sin(s*(poseOf(c,i).rz||0))*.92;
  if(ids.length<2)return{at:[[ids[0],-h(ids[0],1)*.5,1]],span:0};
  const[a,b]=ids,l=h(a,1),r=h(b,-1),half=Math.max(.45,(1.19+wideOf(a)+wideOf(b)+l-r)/2),lo=-half+Math.min(0,l),hi=half+Math.max(0,r),mid=(lo+hi)/2;
  return{at:[[a,-half-mid,1],[b,half-mid,-1]],span:hi-lo};
}
function place(c){
  stageCut=c;
  const out={at:[],span:0,rise:0,x:0},put=(l,y,z)=>{for(const[i,x,side]of l.at)out.at[i]={x,y,z,side};out.span=Math.max(out.span,l.span)};
  if(!c&&S.n>2){live().forEach(i=>out.at[i]={x:(i-(S.n-1)/2)*1.42,y:0,z:0,side:1});out.x=out.at[S.sel].x;return out}
  if(S.n<3){put(line(c,live()),0,0);return out}
  const back=[...live()].reverse().sort((a,b)=>(topOf(b)>1.7)-(topOf(a)>1.7)).slice(0,S.n-2).sort((a,b)=>a-b),front=live().filter(i=>!back.includes(i));
  out.rise=Math.max(.86,...front.map(i=>highOf(c,i)-.62));put(line(c,front),0,0);const l=line(c,back);put(l,out.rise,-1.08);out.step=l.span+1.5;return out;
}
const ZOOM=2.6,REACH=1.1,moved3=c=>!!(c.zoom||c.px||c.py);
function goal(c,aspect){
  if(intro())return peek();
  const o=SHOTS.find(x=>x[0]===(c?c.shot:'full'))[2],full=o===SHOTS[0][2],tn=Math.tan(cam.fov*PI/360),q=place(c);
  const top=Math.max(...live().map(i=>highOf(c,i)+q.at[i].y))+o.m,low=o.b-(full?Math.max(...live().map(i=>poseOf(c,i).low||0)):0),w=o.w+2*Math.max(...live().map(i=>Math.max(wideOf(i),WIDE[dressed(i).acc.find(a=>slotOf(a)==='hand')]||0)))+q.span*(full?1:.92)+(c?0:.1),h=Math.max(top-low,w/aspect);
  const hh=h/2/ZOOM**((c?.zoom||0)*(c?.zoom<0?.7:1));
  return{x:q.x,y:(full?(top+low)/2:top-h/2)-(c?.py||0)*hh*REACH,px:-(c?.px||0)*hh*aspect*REACH,d:hh/tn};
}
const riser=part(new THREE.BoxGeometry(1,1,1),new THREE.MeshStandardMaterial({roughness:.95}),scene,null);riser.visible=false;
const dolls=[];
const paws=document.querySelectorAll('.paw');let beat=0,came3=[],up=still?2:-1;
const unit=()=>Math.min(118,(view.clientWidth-16)/3.95,($('card').offsetTop-8)/1.66);
function peek(){
  const v=view.getBoundingClientRect(),k=$('card').getBoundingClientRect(),u=unit();
  return{x:0,y:.4-(v.height/2-(k.top-v.top))/u,px:0,d:v.height/u/2/Math.tan(cam.fov*PI/360)};
}
function greet(){
  const u=unit(),w=$('card').clientWidth;riser.visible=false;
  live().forEach(i=>{
    if(!ready(S.dolls[i])){if(dolls[i])dolls[i].root.visible=false;return}
    const d=dolls[i]??=makeDoll(),x=(i-1)*1.2,fresh=!came3[i],h=(beat+i)%3;if(!d.root.parent)scene.add(d.root);d.root.visible=true;
    d.look(S.dolls[i],'R');d.face(['open','smile','wink'][h]);const p=h===1?'tilt':'front';
    if(fresh){d.pose('front',{x,y:still?0:-1.5,z:0},1,'R');d.step(1);came3[i]=true}if(i>up)return;d.pose(p,{x,y:0,z:0},1,'R');
    const f=S.dolls[i].fur||own(S.dolls[i])[2],z=u*.2;
    [-1,1].forEach((s,j)=>{const e=paws[i*2+j];e.style.cssText=`visibility:visible;width:${z}px;height:${z*1.08}px;left:${w/2+(x+s*.27)*u-z/2}px;top:${-z*.45}px;background:radial-gradient(circle at 42% 30%,color-mix(in srgb,${f},#fff 16%),${f} 45%,color-mix(in srgb,${f},#000 18%));animation:boing .4s .12s cubic-bezier(.2,1.6,.4,1) both`});
  });
  dirty=true;
}
const GAZE={front:[0,0],up:[-.34,0],down:[.28,0],left:[0,-.45],right:[0,.45]};
function glance(c,yaw,pitch){for(let i=0;i<S.n;i++){const d=dolls[i],m=c?.gaze?.[i]||'front';if(!d)continue;if(m==='cam'){const y=Math.atan2(Math.sin(yaw),Math.cos(yaw)),k=Math.max(0,1-Math.max(0,Math.abs(y)-1.5)/.9);d.gaze(-Math.max(-.12,Math.min(.4,(pitch-.07)*.6))*k,Math.max(-.55,Math.min(.55,y*.6))*k)}else d.gaze(...GAZE[m])}}
function arrange(c){
  const q=place(c);
  for(let i=0;i<4;i++){
    if(i>=S.n){if(dolls[i])dolls[i].root.visible=false;continue}
    const fresh=!dolls[i]||!dolls[i].root.visible,d=dolls[i]??=makeDoll(),h=handOf(q.at[i]);
    if(!d.root.parent)scene.add(d.root);d.root.visible=true;d.look(dressed(i),h);d.face(c?c.face[i]:'open');d.pose(c?c.pose[i]:party||'front',q.at[i],q.at[i].side,h);if(danceOn(c,i))d.dance(c?.beat??beatT);if(fresh)d.step(1);
  }
  glance(c,turn().yaw,turn().pitch);
  riser.visible=q.rise>0;if(q.rise){riser.scale.set(q.step,q.rise,1.1);riser.position.set(0,q.rise/2,-1.18);riser.material.color.set(picOn?pic.avg:S.bg).lerp(new THREE.Color('#fff'),.35)}
}
function aim(c,o,aspect){
  if(picOn){const a=pic.ratio/aspect,t=pic.tex;t.repeat.set(a>1?1/a:1,a>1?1:a);t.offset.set((1-t.repeat.x)/2,(1-t.repeat.y)/2)}
  cam.aspect=aspect;cam.updateProjectionMatrix();const s=o.px||0,tx=o.x+s*Math.cos(o.yaw),tz=-s*Math.sin(o.yaw);rigL.rotation.y=o.yaw;rigL.position.x=o.x;
  cam.position.set(tx+Math.sin(o.yaw)*Math.cos(o.pitch)*o.d,Math.max(.03,o.y+Math.sin(o.pitch)*o.d),tz+Math.cos(o.yaw)*Math.cos(o.pitch)*o.d);cam.lookAt(tx,o.y,tz);
}
const backdrop=()=>{scene.background=picOn?pic.tex:new THREE.Color(S.bg);view.style.background=picOn?pic.avg:S.bg};
async function usePic(file){
  note='';try{
    const url=URL.createObjectURL(file),im=new Image();im.src=url;try{await im.decode()}finally{URL.revokeObjectURL(url)}
    const k=Math.min(1,1800/Math.max(im.width,im.height)),c=document.createElement('canvas'),d=document.createElement('canvas');c.width=Math.max(1,Math.round(im.width*k));c.height=Math.max(1,Math.round(im.height*k));c.getContext('2d').drawImage(im,0,0,c.width,c.height);
    d.width=d.height=1;const g=d.getContext('2d');g.imageSmoothingQuality='high';g.drawImage(c,0,0,1,1);const[r,q,b]=g.getImageData(0,0,1,1).data,tex=new THREE.CanvasTexture(c);tex.colorSpace=THREE.SRGBColorSpace;tex.generateMipmaps=false;tex.minFilter=THREE.LinearFilter;
    pic?.tex.dispose();pic={tex,avg:`rgb(${r},${q},${b})`,ratio:c.width/c.height,id:'pic'+Date.now()};picOn=true;
    const s=document.createElement('canvas');s.width=s.height=72;const f=72/Math.min(c.width,c.height);s.getContext('2d').drawImage(c,36-c.width*f/2,36-c.height*f/2,c.width*f,c.height*f);$('picB').hidden=false;$('picB').firstChild.style.background=`url(${s.toDataURL('image/jpeg',.85)}) center/cover`;
    freshen();sync();
  }catch{note='JPG나 PNG 사진만 쓸 수 있어요.';foot()}
}
const aspect=()=>view.clientWidth/Math.max(1,view.clientHeight);
const outfits=()=>S.step==='shoot'||S.step==='strip'?live().flatMap(i=>S.cuts.flatMap(c=>[dressed(i,c),dressed(i,c.snap)])):live().map(i=>S.dolls[i]);
const todo=new Map(),allReady=()=>outfits().every(ready);let asked=0,waiting=false,shutT=0,shutAt=0;const WAITS={animal:'친구를 데려오고 있어요',sets:'옷 갈아입고 있어요',wear:'옷 갈아입고 있어요',cloth:'옷 갈아입고 있어요',acc:'장식을 달고 있어요'};
for(const k of['click','keydown'])addEventListener(k,e=>{if(waiting&&e.key!=='Tab'&&e.target.closest?.('#panel,nav')&&!e.target.closest('[role=tab],[data-k^=kind]')){e.stopPropagation();e.preventDefault();if(k==='click'&&e.target.closest('#go'))todo.set('go',()=>$('go').click())}},true);
function ensure(then,kind='draw'){
  if(allReady())return true;
  todo.set(kind,then);
  const id=++asked,b=document.body;if(!waiting){waiting=true;const t=S.step==='dress'?WAITS[tab.dress]||WAITS.wear:'소품을 챙기고 있어요';$('drapeT').textContent=t;shutT=setTimeout(()=>{b.classList.add('shut');$('drape').classList.add('on');shutAt=performance.now()},160)}
  const open=async f=>{
    if(id!==asked)return;clearTimeout(shutT);if(b.classList.contains('shut'))await wait(Math.max(0,750-(performance.now()-shutAt)));if(id!==asked)return;
    waiting=false;f();b.classList.remove('shut');setTimeout(()=>{if(!waiting)$('drape').classList.remove('on')},450)};
  Promise.race([Promise.all(outfits().map(fetchDoll)),wait(25000).then(()=>{throw 0})]).then(()=>open(()=>{if(note===LOST)note='';const l=[...todo.values()];todo.clear();l.forEach(f=>f())}),()=>open(()=>{todo.clear();note=LOST;foot()}));
  return false;
}
function refresh(){
  floor.visible=!intro();if(intro()){scene.background=new THREE.Color('#fbdfe3');view.style.background='#fbdfe3';greet();return}
  ensure(()=>{refresh();sync()});
  const c=S.step==='shoot'?cut():null;backdrop();arrange(c);dirty=true;
}
function resize(){if(S.step==='strip')fit();const w=view.clientWidth,h=view.clientHeight;if(!w||!h||S.step==='strip')return;if(intro()&&came3.length)greet();renderer.setPixelRatio(DPR);renderer.setSize(w,h,false);const g=goal(S.step==='shoot'?cut():null,aspect());Object.assign(now,g);draw(1)}
function draw(k){
  const t=turn(),g=goal(S.step==='shoot'?cut():null,aspect());let far=0;if(intro())Object.assign(now,g);
  for(const[a,b]of[['x',g.x],['y',g.y],['d',g.d],['px',g.px],['yaw',t.yaw],['pitch',t.pitch]]){const d=b-now[a];far=Math.max(far,Math.abs(d));now[a]+=d*k}
  if(S.step==='shoot')glance(cut(),now.yaw,now.pitch);const m=dolls.map(d=>d.step(k)).some(Boolean);aim(null,now,aspect());renderer.render(scene,cam);return m||far>.001;
}
const ro=new ResizeObserver(resize);ro.observe(view);
let last=0;
function loop(t){
  requestAnimationFrame(loop);if(S.step==='strip'||document.hidden)return;
  const idle=!still&&!drag;if(!dirty&&(!idle||t-last<33))return;
  const dt=Math.min(.1,(t-last)/1000);last=t;
  if(!still)dolls.forEach((d,i)=>d.breathe(Math.sin(t/620+i*1.7)*.008,t));
  beatT+=dt/BEAT;let on=false;const c=S.step==='shoot'?cut():null;if(!intro())dolls.forEach((d,i)=>{if(i<S.n&&danceOn(c,i)){d.dance(still?.25:beatT);on=true}});
  dirty=draw(still?1:1-Math.exp(-dt*(on?17:11)))&&!on;
}

const CW=900,CH=720;
function photo(c){
  backdrop();arrange(c);glance(c,c.yaw,c.pitch);dolls.forEach(d=>{d.step(1);d.breathe(0)});
  const g=goal(c,CW/CH);renderer.setPixelRatio(1);renderer.setSize(CW,CH,false);aim(c,{...g,yaw:c.yaw,pitch:c.pitch},CW/CH);renderer.render(scene,cam);
  const v=document.createElement('canvas');v.width=CW;v.height=CH;v.getContext('2d').drawImage(renderer.domElement,0,0);
  resize();return v;
}
const snapOf=c=>({pose:[...c.pose],face:[...c.face],prop:c.prop.map(p=>[...p]),gaze:[...c.gaze],shot:c.shot,yaw:c.yaw,pitch:c.pitch,zoom:c.zoom,px:c.px,py:c.py,beat:beatT});
function take(c){c.snap=snapOf(c);c.photo=photo(c.snap);c.look=lookKey();c.url=c.photo.toDataURL('image/jpeg',.8);arrange(c);dirty=true}
const lookKey=()=>JSON.stringify([picOn?pic.id:S.bg,S.dolls.slice(0,S.n)]);
function freshen(then){if(!ensure(()=>{freshen(then);sync();then?.()},'fresh'))return;for(const c of S.cuts)if(c.snap&&c.look!==lookKey()){c.photo=photo(c.snap);c.look=lookKey();c.url=c.photo.toDataURL('image/jpeg',.8)}refresh()}

const wait=ms=>new Promise(r=>setTimeout(r,ms));
let landed=-1e4;
async function shoot(list){
  if(!ensure(()=>{if(S.step==='shoot')shoot(list)},'shoot'))return;
  const id=++shooting;document.body.classList.add('busy');foot();
  for(const i of list){
    S.cut=i;sync();refresh();
    for(const n of[3,2,1]){$('count').innerHTML=`<b>${n}</b>`;await wait(650);if(shooting!==id)return}
    take(cut());$('count').innerHTML='<b class="snap">찰칵!</b>';const f=$('flash');f.classList.remove('on');void f.offsetWidth;f.classList.add('on');sync();
    await wait(650);if(shooting!==id)return;
  }
  stop();if(done()){go('strip');landed=performance.now()}
}
function stop(){shooting++;$('count').textContent='';document.body.classList.remove('busy');sync()}
const LOST='인형을 불러오지 못했어요. 인터넷 연결을 확인하고 다시 골라 주세요.';
const running=()=>document.body.classList.contains('busy'),done=()=>used().every(c=>c.photo);

const D=()=>S.dolls[S.sel],F=S.frame;S.dolls.forEach((d,i)=>{d.home=i});const FRESH=structuredClone(S.dolls),isFresh=()=>JSON.stringify(D())===JSON.stringify(FRESH[D().home]),kept={};
const face5={open:'<circle cx="11" cy="18" r="4.500"/><circle cx="29" cy="18" r="4.500"/>',smile:'<path d="M5 21q6-9 12 0M23 21q6-9 12 0"/>',close:'<path d="M5 16q6 8 12 0M23 16q6 8 12 0"/>',wow:'<circle cx="11" cy="18" r="6.500"/><circle cx="29" cy="18" r="6.500"/>',squint:'<path d="M6 12l9 6-9 6M34 12l-9 6 9 6"/>',wink:'<circle cx="11" cy="18" r="3" fill="currentColor"/><path d="M23 19q6-6 12 0"/>',sad:'<circle cx="11" cy="14" r="2.500" fill="currentColor"/><circle cx="29" cy="14" r="2.500" fill="currentColor"/><path d="M14 27q6-6 12 0"/>',angry:'<path d="M3.500 13.500l13 3M36.500 13.500l-13 3"/><path d="M5.500 15l10 2.300a5 5 0 1 1-10-2.300zM34.500 15l-10 2.300a5 5 0 1 0 10-2.300z" fill="currentColor" stroke="none"/><path d="M27 2l1 3-3 2M31 1.500l1 2.500 3 .5M36 7l-2 1 .5 3M27 9.500l3 0 1.500 2.500" stroke-width="1.700"/>',cry:'<path d="M5 12q6 7 12 0M23 12q6 7 12 0"/><path d="M11 21l-2.500 5a2.800 2.800 0 1 0 5 0zM29 21l-2.500 5a2.800 2.800 0 1 0 5 0z" fill="currentColor" stroke="none"/>'};
const svg=(p,line)=>`<svg viewBox="0 0 40 36" ${line?'fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"':'fill="currentColor"'}>${p}</svg>`;
const ic=(v,l,inner,st)=>`<button class="ic" data-v="${v}"${st?` style="${st}"`:''}>${inner}<em>${l}</em></button>`;
const tx=(v,l)=>`<button class="tx" data-v="${v}">${l}</button>`;
const LINES={dice:'<g transform="rotate(-14 12 12)"><rect x="3" y="3" width="18" height="18" rx="5" fill="var(--red)" stroke="none"/><path d="M8 8v.01M16 8v.01M12 12v.01M8 16v.01M16 16v.01" stroke="#fff" stroke-width="3.400"/></g>',undo:'<path d="M8.500 5L4 9.500 8.500 14M4.500 9.500H14a5 5 0 0 1 0 10h-3.500"/>',trash:'<g fill="currentColor" stroke="currentColor" stroke-width="2"><path d="M6 8.500h12l-.9 10.200a1.500 1.500 0 0 1-1.500 1.300H8.400a1.500 1.500 0 0 1-1.500-1.300z"/></g><path d="M4 5.500h16M10 3.200h4"/><g stroke="var(--hole,#fff)" fill="none" stroke-width="2"><path d="M10 12v4.500M14 12v4.500"/></g>',camera:'<g fill="currentColor" stroke="currentColor" stroke-width="2"><path d="M8.200 6.500L9.600 4.500h4.800l1.400 2h2.700A2.500 2.500 0 0 1 21 9v8a2.500 2.500 0 0 1-2.500 2.500h-13A2.500 2.500 0 0 1 3 17V9a2.500 2.500 0 0 1 2.500-2.500z"/></g><g stroke="var(--hole,#fff)" fill="none" stroke-width="2"><circle cx="12" cy="12.800" r="3.600" stroke-width="2.400"/></g>',retry:'<path d="M4.500 11a7.700 7.700 0 0 1 13.300-4l1.700 1.700M19.500 4v4.700h-4.700M19.500 13a7.700 7.700 0 0 1-13.300 4l-1.700-1.700M4.500 20v-4.700h4.700"/>',photo:'<g fill="currentColor" stroke="currentColor" stroke-width="2"><rect x="3.500" y="5" width="17" height="14" rx="3.500"/></g><circle cx="9" cy="9.700" r="1.700" fill="var(--hole,#fff)" stroke="none"/><g stroke="var(--hole,#fff)" fill="none" stroke-width="2"><path d="M5 16.500l3.800-3.200 2.700 2 3.500-4 4 4.200"/></g>',share:'<path d="M12 14.500V4M8 7.500 12 3.500l4 4M5 12.500V18a2.500 2.500 0 0 0 2.500 2.500h9A2.500 2.500 0 0 0 19 18v-5.500"/>',save:'<path d="M12 4v10.500M7.300 10.300L12 15l4.700-4.700M5 19.800h14"/>',stop:'<rect x="7" y="7" width="10" height="10" rx="2.500" fill="currentColor"/>',home:'<g fill="currentColor" stroke="currentColor" stroke-width="2"><path d="M4.500 11.300L12 4.800l7.500 6.500V18a2 2 0 0 1-2 2h-11a2 2 0 0 1-2-2z"/></g><g stroke="var(--hole,#fff)" fill="none" stroke-width="2"><path d="M12 20v-4.500" stroke-width="4"/></g>',center:'<path d="M4 8.500V7a3 3 0 0 1 3-3h1.500M15.500 4H17a3 3 0 0 1 3 3v1.500M20 15.500V17a3 3 0 0 1-3 3h-1.500M8.500 20H7a3 3 0 0 1-3-3v-1.500"/><circle cx="12" cy="12" r="2.200" fill="currentColor"/>',plus:'<path d="M12 5.500v13M5.500 12h13"/>',minus:'<path d="M5.500 12h13"/>',next:'<path d="M9.500 5.500L16 12l-6.500 6.500"/>',spin:'<path d="M19.500 12a7.500 7.500 0 1 1-2.300-5.400l1.800 1.800M19.500 3.800v4.900h-4.900"/>',haul:'<path d="M12 4v16M4 12h16M9.500 6L12 3.500 14.500 6M9.500 18l2.500 2.500 2.500-2.500M6 9.500L3.500 12 6 14.500M18 9.500l2.500 2.500-2.500 2.500"/>',doll:'<g fill="currentColor" stroke="currentColor" stroke-width="2"><circle cx="6.300" cy="7.300" r="2.700"/><circle cx="17.700" cy="7.300" r="2.700"/><ellipse cx="12" cy="13.400" rx="8.400" ry="6.900"/></g><g stroke="var(--hole,#fff)" fill="none" stroke-width="2"><path d="M8.600 12.800v.01M15.400 12.800v.01" stroke-width="2.600"/><path d="M10.500 15.600q.8 1 1.500 0 .7 1 1.500 0" stroke-width="1.500"/></g>',t_animal:'<g fill="currentColor" stroke="currentColor" stroke-width="2"><circle cx="6.300" cy="7.300" r="2.700"/><circle cx="17.700" cy="7.300" r="2.700"/><ellipse cx="12" cy="13.400" rx="8.400" ry="6.900"/></g><g stroke="var(--hole,#fff)" fill="none" stroke-width="2"><path d="M8.600 12.800v.01M15.400 12.800v.01" stroke-width="2.600"/><path d="M10.500 15.600q.8 1 1.500 0 .7 1 1.500 0" stroke-width="1.500"/></g>',t_look:'<g fill="currentColor" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="8.500"/></g><g stroke="var(--hole,#fff)" fill="none" stroke-width="2"><path d="M8.800 10v.01M15.200 10v.01" stroke-width="2.800"/><path d="M8.500 14.200q3.500 3.600 7 0"/></g>',t_sets:'<g fill="currentColor" stroke="currentColor" stroke-width="2"><path d="M9 4.200q3 2.200 6 0l1.300 4.300-1.300 2.700 4.700 6.800q-7.700 4-15.400 0L9 11.200 7.700 8.500z"/></g><g stroke="var(--hole,#fff)" fill="none" stroke-width="2"><path d="M9.500 11.400q2.500 1 5 0" stroke-width="1.900"/></g>',t_wear:'<g fill="currentColor" stroke="currentColor" stroke-width="2"><path d="M8.700 4.500q3.300 3 6.600 0l5 3-2 4.300-1.800-.7v7.400a1.500 1.500 0 0 1-1.500 1.500H9a1.500 1.500 0 0 1-1.500-1.500v-7.400l-1.800.7-2-4.300z"/></g><g stroke="var(--hole,#fff)" fill="none" stroke-width="2"><path d="M12 15.900c-1.900-1.300-2.300-2.300-1.700-3 .6-.7 1.400-.3 1.700.3.300-.6 1.100-1 1.700-.3.600.7.200 1.700-1.700 3z" fill="var(--hole,#fff)" stroke-width=".6"/></g>',t_acc:'<g fill="currentColor" stroke="currentColor" stroke-width="2"><path d="M10.500 11.500C8.500 7.500 4 6 3.600 8.500q-.5 3 0 6.200C4 17.300 8.500 15.500 10.500 11.500zM13.500 11.500c2-4 6.500-5.500 6.900-3q.5 3 0 6.200c-.4 2.600-4.900.8-6.900-3.200zM11 14l-2 5M13 14l2 5"/></g><circle cx="12" cy="11.600" r="2.900" fill="currentColor" stroke="var(--hole,#fff)" stroke-width="1.700"/>',t_pose:'<circle cx="12" cy="6" r="3.400" fill="currentColor" stroke-width="1.400"/><path d="M5 9.800q3.500 3.200 7 3.200t7-3.200M12 13.500v2M12 15.200l-2.600 4.800M12 15.200l2.600 4.800" stroke-width="4"/>',t_prop:'<path d="M9.500 14.500L4.800 19.800" stroke-width="3.200"/><g fill="currentColor" stroke="currentColor" stroke-width="2"><path d="M14.200 3.800l1.900 3.900 4.200.6-3 3 .7 4.200-3.800-2-3.800 2 .7-4.200-3-3 4.200-.6z"/></g>',t_shot:'<path d="M16.500 16.500l3.300 3.300" stroke-width="3.400"/><g fill="currentColor" stroke="currentColor" stroke-width="2"><circle cx="10.800" cy="10.800" r="6.800"/></g><g stroke="var(--hole,#fff)" fill="none" stroke-width="2"><path d="M10.800 8v5.600M8 10.800h5.600"/></g>',t_pen:'<g fill="currentColor" stroke="currentColor" stroke-width="2"><path d="M4.500 19.500l1.200-4.600L15.600 5a1.900 1.900 0 0 1 2.700 0l.7.700a1.900 1.900 0 0 1 0 2.700L9.100 18.300z"/></g><g stroke="var(--hole,#fff)" fill="none" stroke-width="2"><path d="M13.700 7.300l3 3" stroke-width="1.900"/></g>',t_text:'<path d="M5.500 6.500h13M12 6.500V18.500" stroke-width="4"/>',t_frame:'<g fill="currentColor" stroke="currentColor" stroke-width="2"><rect x="6" y="3" width="12" height="18" rx="2.500"/></g><g fill="var(--hole,#fff)" stroke="none"><rect x="8" y="5.300" width="8" height="3.700" rx="1.200"/><rect x="8" y="10.200" width="8" height="3.700" rx="1.200"/><rect x="8" y="15.100" width="8" height="3.700" rx="1.200"/></g>'};
const ico=k=>`<svg class="ln" viewBox="0 0 24 24" aria-hidden="true">${LINES[k]}</svg>`;
const paint=(b,k,l,bare)=>{const h=k+l+bare;if(b.dataset.h===h)return;b.dataset.h=h;b.classList.toggle('bare',!!bare);b.innerHTML=ico(k)+(bare?'':`<span>${l}</span>`);if(bare){b.setAttribute('aria-label',l);b.title=l}else{b.removeAttribute('aria-label');b.removeAttribute('title')}};
const sw=l=>`<button class="sw" data-v="on">${l}<i></i></button>`;
const GAZES=[['front','정면'],['cam','카메라'],['up','위'],['down','아래'],['left','왼쪽'],['right','오른쪽']];
const reel=(l,hidden='',chip=tx)=>{const go=(d,t)=>`<button class="hop" data-d="${d}" aria-label="${t}">${ico('next')}</button>`;return go(-1,'이전')+`<label><span></span><select>${hidden?`<option value="?" hidden disabled>${hidden}</option>`:''}${l.map(([k,n])=>`<option value="${k}">${n}</option>`).join('')}</select></label>`+go(1,'다음')+l.map(o=>chip(...o)).join('')};
const squig='M5 25C10 8 15 8 19 19s10 9 16-8',inky=(w,c,x='')=>`<path d="${squig}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" ${x}/>`,trail=c=>[[7,24],[20,16],[33,9]].map(([x,y])=>`<path transform="translate(${x-7} ${y-7})scale(.58)" d="${c}" fill="var(--red)"/>`).join('');
const NIBPIC={pen:inky(4,'var(--red)'),marker:inky(10,'#d93a4e66'),edge:inky(9,'var(--red)')+inky(4.5,'#fff'),neon:inky(10,'#ff8fa355')+inky(6.5,'#ff6f88aa')+inky(2.6,'#fff'),dots:inky(5,'var(--red)','stroke-dasharray=".1 8.4"'),heart:trail('M12 20.500C4 14.500 3 10.500 4.800 7.800 7 4.800 10.600 5.800 12 8.500c1.400-2.700 5-3.700 7.200-.7 1.800 2.700.8 6.700-7.200 12.700z'),star:trail('M12 3.500l2.600 5.300 5.900.8-4.300 4.100 1 5.800-5.200-2.800-5.200 2.800 1-5.800-4.300-4.100 5.900-.8z'),rub:'<g transform="rotate(-35 20 18)"><rect x="7" y="11" width="26" height="14" rx="4.500" fill="#d9cfd3"/><path d="M19 11h9.500a4.500 4.500 0 0 1 4.500 4.500v5a4.500 4.500 0 0 1-4.500 4.500H19z" fill="var(--red)"/></g>'};
const co=(list,name,base)=>(base?`<button class="co" data-v="" title="원래 색" aria-label="${name} 원래 색"><i></i></button>`:'')+list.map(h=>{const[l,c]=Array.isArray(h)?h:['',h];return`<button class="co" data-v="${c}" title="${l||name}" aria-label="${name} ${l||c}"><i style="background:${c}"></i></button>`}).join('')+`<label class="co own" title="직접 고르기"><i></i><input type="color" aria-label="${name} 직접 고르기"></label>`;
const rng=(k,a,b,l)=>`<label class="rng"><span>${a}</span><input type="range" data-r="${k}" min="-1" max="1" step=".01" value="0" aria-label="${l}"><span>${b}</span></label>`;
const row=(k,title,html,if_,grid)=>({k,title,html,if_,grid}),none=()=>ic('','없음',svg(NONE_ICON));
const doll=(k,after)=>({get:()=>D()[k],set:v=>{D()[k]=v;after?.(v)}});
const who=k=>({get:()=>cut()[k][S.sel],set:v=>{cut()[k][S.sel]=v}});
const frame=k=>({get:()=>F[k],set:v=>{F[k]=v}});
const PARTS=[['top','상의'],['outer','아우터'],['bottom','하의'],['sock','양말'],['shoe','신발'],['glove','장갑']],partNow=()=>wornOf(D(),seek.wear)!=='none'?seek.wear:'';
const dyed=()=>partNow()&&!off(partNow())&&!FIXED[wornOf(D(),partNow())];
const partOf=n=>({get:()=>D()[LAYERS[partNow()||'top'][n]],set:v=>{D()[LAYERS[partNow()][n]]=v}}),setOf=v=>{const[g,i]=v.split('/');return SETS.find(x=>x[0]===g)[1][i][1]};
let first=[];const firstly=(b,cur)=>{const d=D(),g=wornOf(d,seek.wear);if(first[0]===d&&first[1]===seek.wear&&first[2]===g)return;first=[d,seek.wear,g];const old=!HEX.test(cur)||PJC.some(x=>x[1]===cur.toLowerCase());b.hidden=old;b.dataset.v=old?'':cur;b.firstChild.style.background=cur};
let accSel='';const inPlace=n=>D().acc.filter(a=>PLACES[n].slice(1).includes(slotOf(a))),accNow=()=>{const l=inPlace(+seek.acc.slice(3));return l.includes(accSel)?accSel:l.at(-1)||''};
let hinted=true;const moveNow=()=>{const a=S.step==='dress'&&tab.dress==='acc'?accNow():'';return MOVES.includes(a)?a:''},rimsOn=()=>S.step==='dress'&&tab.dress==='acc'?RIMS.includes(accNow()):S.step==='shoot'&&tab.shoot==='prop'&&seek.prop==='prop1'&&dressed(S.sel,cut()).acc.some(a=>RIMS.includes(a));
let markSel='';const markNow=()=>D().marks[markSel]?markSel:Object.keys(D().marks).at(-1)||'';
const orig=(k,base)=>({get:()=>D()[k]||'',set:v=>{D()[k]=v||null},base});
const FIRST={theme:'all',wear:'top',acc:'acc0',set:'set0',look:'eye',pose:'pose',prop:'prop2',paint:'color',iris:'both'},seek={...FIRST},THEMES=SETS.map(x=>x[0]),tagsOf=(()=>{const m=new Map(),add=(k,g)=>{if(k&&k!=='none')(m.get(k)||m.set(k,new Set()).get(k)).add(g)};for(const[g,l]of SETS)for(const[,d]of l){for(const k in LAYERS)add(wornOf(d,k),g);d.acc.forEach(a=>add(a,g))}for(const g in ALSO)ALSO[g].forEach(k=>add(k,g));return k=>m.get(k)||new Set([THEMES[0]])})(),lens=k=>({get:()=>seek[k],set:v=>{seek[k]=v}});
const BRUSHES=[['pen','기본'],['marker','형광펜'],['edge','테두리펜'],['neon','네온펜'],['dots','점선'],['heart','하트'],['star','별']],pen={brush:'pen',color:'#d93a4e',nib:'mid',last:'mid',focus:slim.matches?'1':'all',marks:{tall:[],grid:[],one:[]}},penOn=()=>S.step==='strip'&&tab.strip==='pen';
const PEACE=['vee','gyaru'],strike=(c,i,v)=>{c.pose[i]=v;if(!PEACE.includes(v))c.prop[i]=c.prop[i].filter(a=>a!=='vstick')};
const BIND={
  animal:{...doll('animal'),set:v=>{const d=D();d.animal=v;const m={...d.marks};for(const k in m)if(barred(v,k))delete m[k];d.marks=m}},fur:orig('fur',()=>own(D())[2]),coat:{has:()=>!!D().coat,set:()=>{D().coat=!D().coat}},coatC:doll('coatC'),ear:orig('ear',()=>EAR_OWN[D().animal]),iris:{get:()=>(seek.iris==='right'?irisR(D()):D().iris)||'',set:v=>{const d=D(),r=irisR(d);v||=null;if(seek.iris!=='right')d.iris=v;d.irisR=seek.iris==='left'?r:v},base:()=>'#4a3a3c'},kindiris:lens('iris'),split:{has:()=>seek.iris!=='both',set:()=>{const d=D();if(seek.iris==='both'){seek.iris='left';return}d.iris=(seek.iris==='right'?irisR(d):d.iris)||null;d.irisR=d.iris;seek.iris='both'}},eye:{get:()=>D().eye||EYE_OWN[D().animal]||'flat',set:v=>{D().eye=v}},
  top:doll('top'),outer:doll('outer'),bottom:doll('bottom'),sock:doll('sock'),glove:doll('glove'),shoe:doll('shoe'),color:partOf(0),pattern:partOf(1),
  set:{has:v=>{const s=setOf(v),d=D();return Object.keys(LAYERS).every(k=>{const n=wornOf(s,k);return n===wornOf(d,k)&&(n==='none'||LAYERS[k].every(c=>s[c]===d[c]))})&&s.acc.length===d.acc.length&&s.acc.every(a=>d.acc.includes(a))},set:v=>{const d=D(),{acc,accC,...s}=setOf(v);Object.assign(d,s);d.acc=[...acc];d.accC={...accC}}},
  acc:{has:v=>D().acc.includes(v),set:v=>{const d=D();if(d.acc.includes(v))d.acc=d.acc.filter(x=>x!==v);else{d.acc=[...d.acc.filter(x=>slotOf(x)!==slotOf(v)),v];d.move={...d.move};delete d.move[v];accSel=v;hinted=true}}},
  kindset:lens('set'),kindwear:lens('wear'),kindacc:lens('acc'),kindlook:lens('look'),kindprop:lens('prop'),kindpose:lens('pose'),kindpaint:lens('paint'),patch:doll('patch'),perch:doll('perch'),move:{has:()=>false,set:v=>{const a=moveNow(),m={...D().move},[x,y]=m[a]||[0,0],n=.04;if(v)m[a]=reined(a,[x+({left:-n,right:n}[v]||0),y+({up:n,down:-n}[v]||0)]);else delete m[a];D().move=m}},
  mark:{has:v=>!!D().marks[v],set:v=>{const m={...D().marks};if(m[v])delete m[v];else{m[v]=[...markOf(v)[4]];markSel=v;hinted=true}D().marks=m}},
  markside:{get:()=>{const p=D().marks[markNow()];return p?p[0]>0?'right':'left':''},set:v=>{const k=markNow(),p=D().marks[k];D().marks={...D().marks,[k]:[Math.abs(p[0])*(v==='right'?1:-1),p[1]]}}},
  markLow:{has:()=>!!markNow()&&markLow(D(),markNow()),set:()=>{D().markU={...D().markU,[markNow()]:!markLow(D(),markNow())}}},
  markColor:{get:()=>D().markC[markNow()]||'',set:v=>{const c={...D().markC};if(v)c[markNow()]=v;else delete c[markNow()];D().markC=c},base:()=>markOf(markNow())?.[2]||'#fff'},
  sleeve:doll('sleeve'),accColor:{get:()=>D().accC[accNow()]||'',set:v=>{const a=accNow();if(v)D().accC={...D().accC,[a]:v};else{const c={...D().accC};delete c[a];D().accC=c}},base:()=>accNow()?accOf(accNow())[3]:'#fff'},

  pose:{get:()=>cut().pose[S.sel],set:v=>{const c=cut(),i=S.sel;strike(c,i,v);if(PEACE.includes(v)&&!has(i,'hand'))c.prop[i]=[...c.prop[i],'vstick']}},dance:{get:()=>danceOn(cut(),S.sel)?cut().pose[S.sel]:'',set:v=>strike(cut(),S.sel,v||'front')},face:who('face'),gaze:who('gaze'),shot:{get:()=>moved3(cut())?'':cut().shot,set:v=>{Object.assign(cut(),{shot:v,zoom:0,px:0,py:0})}},bg:{get:()=>picOn?'pic':S.bg,set:v=>{if(v==='pic'){picOn=!!pic;return}picOn=false;S.bg=v}},
  ink:{get:()=>pen.color,set:v=>{pen.color=v;if(pen.nib==='rub')pen.nib=pen.last}},brush:{get:()=>pen.nib==='rub'?'rub':pen.brush,set:v=>{if(v==='rub'){pen.nib=v;return}pen.brush=v;if(pen.nib==='rub')pen.nib=pen.last}},nib:{get:()=>pen.nib,set:v=>{if(v!=='rub')pen.last=v;pen.nib=v}},focus:{get:()=>pen.focus,set:v=>{pen.focus=v}},
  count:{get:()=>S.one?'one':'four',set:v=>{S.one=v==='one';S.cut=0;pen.focus=S.one||!slim.matches?'all':'1';}},layout:frame('layout'),fcolor:frame('color'),font:frame('font'),dateOn:frame('dateOn')};
const subs=(k,l,more='')=>['<div class="subs">',row('kind'+k,'',l.map(([v,n])=>`<button class="tx" data-v="${v}">${n}</button>`).join('')),more+'</div>'],concept='<label class="flt"><span>컨셉</span><select aria-label="컨셉으로 모아보기"><option value="all">모든 컨셉</option>'+THEMES.map(g=>`<option value="${g}">${g}</option>`).join('')+'</select></label>',at=(t,k,v)=>()=>S.step==='dress'&&tab.dress===t&&(!k||seek[k]===v),none2='<p class="none" data-none hidden>이 컨셉에는 없어요. <button data-all>모두 보기</button></p>';
const IRIS=[['갈색','#7a4a32'],['회색','#7d7a88'],['파랑','#3f69b8'],['하늘','#4f9fd0'],['초록','#3f8a5c'],['보라','#7a55b0'],['분홍','#d85f8c'],['빨강','#c23340'],['호박','#d08a1e']];
const HOLD=[['머리','head'],['얼굴','face'],['손','hand']];
const PAGES={
  dress:[['animal','동물',[row('animal','',ANIMALS.map(([k,l])=>ic(k,l,head(k))).join('')),row('fur','털색',co(FURN,'털색',1)),row('coat','',sw('이마 줄무늬')),row('coatC','줄무늬 색',co(FURN,'줄무늬 색'),()=>D().coat),row('ear','귀 안쪽',co(PTC,'귀 안쪽',1),()=>EAR_OWN[D().animal])]],
    ['look','얼굴',[...subs('look',[['eye','눈'],['mark','얼굴 장식']]),row('eye','눈',EYES.map(([k,l])=>ic(k,l,svg(EYE_ICON[k]))).join(''),()=>seek.look==='eye',1),row('mark','얼굴 장식',MARKS.map(([k,l,c])=>ic(k,l,`<img src="${drawMark(k,c,1).toDataURL()}" alt="">`)).join(''),()=>seek.look==='mark',1)]],
    ['sets','세트',[...subs('set',SETS.map(([g],n)=>['set'+n,g]),[-1,1].map(d=>`<button class="nudge" data-d="${d}" aria-label="${d<0?'이전':'다음'} 분류"></button>`).join('')),...SETS.map(([g,l],n)=>row('set'+n,g,l.map(([t],i)=>ic(g+'/'+i,t,thumb(g+t))).join(''),()=>seek.set==='set'+n,1))]],
    ['wear','옷',[...subs('wear',PARTS,concept),...[['top','상의',TOPS],['outer','아우터',OUTERS],['bottom','하의',BOTTOMS],['sock','양말',SOCKS],['shoe','신발',SHOES],['glove','장갑',GLOVES]].map(([k,t,l])=>row(k,t,l.map(([v,n])=>ic(v,n,v==='none'?svg(NONE_ICON):thumb(v))).join(''),()=>seek.wear===k&&!off(k),1)),none2,'<p class="none" id="noWear" hidden></p>']],
    ['acc','장식',[...subs('acc',PLACES.map(([t],n)=>['acc'+n,t]),concept),...PLACES.map(([t,...s],n)=>row('acc'+n,t,none()+ACCS.filter(x=>s.includes(x[2])&&(!x[4]||RIMS.includes(x[0]))).sort((a,b)=>RIMS.includes(b[0])-RIMS.includes(a[0])).map(([k,l])=>ic(k,l,thumb(k))).join(''),()=>seek.acc==='acc'+n,1)),none2]]],
  shoot:[['pose','포즈',[...subs('pose',[['pose','포즈'],['face','표정'],['gaze','시선'],['dance','춤']]),...[['pose','포즈',reel(POSES,'춤추는 중')],['face','표정',reel(FACES,'',(k,l)=>ic(k,l,svg(face5[k],!['open','wow'].includes(k))))],['gaze','시선',reel(GAZES)],['dance','춤',reel([['','안 추기'],...DANCES])]].map(([k,t,h])=>row(k,t,h,()=>hops.matches||seek.pose===k))]],
    ['prop','소품',[...subs('prop',[2,0,1].map(n=>['prop'+n,HOLD[n][0]])),...HOLD.map(([t,...s],n)=>row('prop'+n,t,none()+ACCS.filter(x=>x[4]&&s.includes(x[2])).map(([k,l])=>ic(k,l,thumb(k))).join(''),()=>seek.prop==='prop'+n,1))]],
    ['shot','거리',[row('shot','거리',reel(SHOTS,'직접 맞춤')),rng('zoom','멀리','가까이','거리')+rng('py','아래','위','위아래 위치')+rng('px','왼쪽','오른쪽','좌우 위치')]],
    ['bg','배경',[row('bg','배경','<label class="tx pic"><input type="file" id="pic" accept="image/*">'+ico('photo')+'<span>사진 넣기</span></label><button class="co" data-v="pic" id="picB" aria-label="내 사진 배경" hidden><i></i></button>'+co(BGS,'배경'))]]],
  strip:[['pen','낙서',[row('ink','펜 색',co(INKS,'펜 색')),row('brush','펜 종류',[...BRUSHES,['rub','지우개']].map(([k,l])=>ic(k,l,svg(NIBPIC[k]))).join(''),null,1),row('nib','펜 굵기',NIBS.slice(0,3).map(([k,l],i)=>`<button class="tx" data-v="${k}" aria-label="${l}" title="${l}"><i style="width:${7+i*6}px;height:${7+i*6}px"></i></button>`).join('')),row('focus','크게 보기',tx('all','전체')+[1,2,3,4].map(n=>`<button class="tx" data-v="${n}" aria-label="${n}번 컷">${n}</button>`).join(''),()=>!S.one)]],
    ['text','글자',['<div class="row"><h3><label for="text">문구</label></h3><input type="text" id="text" maxlength="24" autocomplete="off" placeholder="이름이나 한마디"></div>',row('font','글씨',tx('hand','손글씨')+tx('basic','기본')),row('dateOn','',sw('날짜 넣기')),'<div class="row" id="dateRow"><input type="date" id="date" aria-label="날짜"></div>']],
    ['frame','프레임',[row('fcolor','프레임 색',co(FRAMES,'프레임 색')),row('layout','모양',tx('tall','세로 네 칸')+tx('grid','두 칸씩'),()=>!S.one)]]]};
const off=k=>k==='bottom'&&ONEPIECE.includes(D().top);
let eyed=null;const irisOn=()=>at('look','look','eye')()&&IRIS_ON.includes(D().eye||EYE_OWN[D().animal]||'flat');
const TONE=[row('sleeve','',sw('소매 걷기'),()=>(at('wear','wear','top')()||at('sets')())&&D().top==='shirt'&&UNDER_OPEN.includes(D().outer)),
  '<div class="mix">',row('kindpaint','',tx('color','색')+tx('pattern','무늬'),()=>at('wear')()&&dyed()),row('color','','<button class="co now" data-v="" title="처음 색" aria-label="옷 색 처음 색" hidden><i></i></button>'+co(PJC,'옷 색'),()=>at('wear','paint','color')()&&dyed()),row('pattern','',PATTERNS.map(([k,l])=>`<button class="co" data-v="${k}" title="${l}" aria-label="${l}"><i></i></button>`).join(''),()=>at('wear','paint','pattern')()&&dyed()),'</div>',
  '<div class="duo">',row('kindiris','눈 색',[['left','왼쪽 눈'],['right','오른쪽 눈']].map(([k,l])=>`<button class="orb" data-v="${k}" aria-label="${l}"><i></i></button>`).join(''),irisOn),row('split','눈 색 방식',sw('양쪽 다르게'),irisOn),'</div>',row('iris','눈 색',co(IRIS,'눈 색',1),irisOn),
  '<div class="mix">',row('markside','위치',tx('left','왼쪽')+tx('right','오른쪽'),()=>at('look','look','mark')()&&markNow()&&!markOf(markNow())[5]&&!markOf(markNow())[7]),row('markColor','색',co(PJC,'스티커 색',1),()=>at('look','look','mark')()&&markNow()),'</div>',
  '<div class="grow" id="grow"><label class="rng"><span></span><input type="range" id="markS" min="-1" max="1" step=".01" value="0"><span></span></label>',row('markLow','',sw('눈 아래로'),()=>at('look','look','mark')()&&markNow()&&markNow()!=='shade'),'</div>',
  row('move','옮기기',[['left','왼쪽으로',180],['right','오른쪽으로',0],['up','위로',270],['down','아래로',90]].map(([k,l,r])=>`<button class="tx go" data-v="${k}" aria-label="${l}"><svg viewBox="0 0 24 24" style="transform:rotate(${r}deg)"><path d="m9 5 7 7-7 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button>`).join('')+`<button class="tx go" data-v="" aria-label="처음 자리" title="처음 자리">${ico('center')}</button>`,()=>!!moveNow()),
  '<div class="mix">',row('patch','위치',tx('right','왼쪽')+tx('left','오른쪽'),()=>at('acc')()&&SIDED.includes(accNow())),row('perch','',sw('올려쓰기'),()=>rimsOn()),row('accColor','색',co(PJC,'장식 색',1),()=>at('acc')()&&accNow()&&!!accOf(accNow())[3]),'</div>'];
for(const[k,on,no]of[['dateOn','on','off'],['sleeve','roll','down'],['perch','up','on']]){const{get,set}=BIND[k];BIND[k]={has:()=>get()===on,set:()=>set(get()===on?no:on)}}
SETS.forEach((_,n)=>BIND['set'+n]=BIND.set);HOLD.forEach(([,...s],n)=>{BIND['prop'+n]={has:v=>v?cut().prop[S.sel].includes(v):!cut().prop[S.sel].some(a=>s.includes(slotOf(a))),set:v=>{const c=cut(),i=S.sel,rest=c.prop[i].filter(a=>!s.includes(slotOf(a)));if(!v||c.prop[i].includes(v)){c.prop[i]=rest;return}c.prop[i]=[...rest,v];if(STICKS.includes(v)&&!(v==='vstick'&&c.pose[i]==='gyaru'))c.pose[i]='vee';if(HUGS.includes(v))c.pose[i]='hug'}}});PLACES.forEach((_,n)=>BIND['acc'+n]={has:v=>v?BIND.acc.has(v):!inPlace(n).length,set:v=>{if(v)BIND.acc.set(v);else{const w=inPlace(n);D().acc=D().acc.filter(a=>!w.includes(a))}}});
const tab={dress:'animal',shoot:'pose',strip:'pen'};
const rowHtml=r=>typeof r==='string'?r:`<div class="row" data-row="${r.k}">${r.title&&!r.grid?`<h3>${r.title}</h3>`:''}<div class="opts${r.grid?' grid':''}" data-k="${r.k}" role="group" aria-label="${r.title||{kindset:'컨셉',color:'옷 색',pattern:'무늬',animal:'동물'}[r.k]||'종류'}">${r.html}</div></div>`;
for(const p in PAGES)$(p+'Body').innerHTML=`<div class="tabs" role="tablist">${PAGES[p].map(([k,l])=>`<button role="tab" data-t="${k}">${ico({bg:'photo'}[k]||'t_'+k)}${l}</button>`).join('')}</div>`+PAGES[p].map(([k,,rows])=>`<div data-tab="${k}">${rows.map(rowHtml).join('')}</div>`).join('');
$('tone').innerHTML=TONE.map(rowHtml).join('');
$('mode').innerHTML=rowHtml(row('count','',tx('four','네 컷')+tx('one','한 컷')));
$('cuts').innerHTML=S.cuts.map((_,i)=>`<button data-i="${i}" aria-label="${i+1}번째 컷">${i+1}</button>`).join('');
const ALL=[...Object.values(PAGES).flat().flatMap(t=>t[2]),...TONE];

const boxes=[...document.querySelectorAll('.opts')];let hold=null,moved=false;
function edge(b){if(b.classList.contains('grid'))return;const m=b.scrollWidth-b.clientWidth,x=b.scrollLeft;b.style.setProperty('--l',x>2?'30px':'0px');b.style.setProperty('--r',m>2&&x<m-2?'30px':'0px');for(const n of b.closest('.subs')?.querySelectorAll('.nudge')||[])n.disabled=n.dataset.d<0?x<=2:x>=m-2}
function reveal(b,smooth){
  const o=b.querySelector('[aria-pressed=true]'),m=b.scrollWidth-b.clientWidth;if(!o||!b.clientWidth||m<2){edge(b);return}
  const p=o.offsetWidth*.7,x0=o.offsetLeft-b.offsetLeft,x=b.scrollLeft;let to=x0-p<x?x0-p:x0+o.offsetWidth+p>x+b.clientWidth?x0+o.offsetWidth+p-b.clientWidth:x;
  if(to!==x)b.scrollTo({left:Math.max(0,Math.min(m,to)),behavior:smooth&&!still?'smooth':'instant'});edge(b);
}
for(const n of document.querySelectorAll('.nudge'))n.onclick=()=>{const b=n.closest('.subs').querySelector('.opts');b.scrollBy({left:n.dataset.d*b.clientWidth*.7,behavior:still?'instant':'smooth'})};
const bo=new ResizeObserver(es=>es.forEach(e=>reveal(e.target)));
for(const b of boxes){
  bo.observe(b);b.addEventListener('scroll',()=>edge(b),{passive:true});
  b.addEventListener('pointerdown',e=>{moved=false;if(e.pointerType==='mouse'&&e.button===0)hold={b,x:e.clientX,s:b.scrollLeft}});
  b.addEventListener('click',e=>{if(moved){e.stopPropagation();e.preventDefault();moved=false}},true);
  const sel=b.querySelector('select');if(sel)sel.onchange=()=>sel.value==='?'?sync():change(b.dataset.k,sel.value);
  b.onclick=e=>{const h=e.target.closest('.hop');if(h){const l=[...sel.options].filter(o=>!o.hidden),i=l.indexOf(sel.selectedOptions[0]),d=+h.dataset.d;change(b.dataset.k,l[i<0?(d>0?0:l.length-1):(i+d+l.length)%l.length].value);return}const o=e.target.closest('button[data-v]');if(o)change(b.dataset.k,o.dataset.v,true)};
  b.oninput=e=>{if(e.target.type==='color')change(b.dataset.k,e.target.value)};
}
addEventListener('pointermove',e=>{if(!hold)return;const d=e.clientX-hold.x;if(Math.abs(d)>5)moved=true;if(moved)hold.b.scrollLeft=hold.s-d});
for(const k of['pointerup','pointercancel'])addEventListener(k,()=>{hold=null});

let texKey='';
function patterns(){
  const k=BIND.color.get();if(k===texKey)return;texKey=k;const b=document.querySelector('[data-k=pattern]');
  PATTERNS.forEach(([p],i)=>{const t=patternTex(k,p);b.children[i].firstChild.style.background=`url(${t.image.toDataURL()}) 0 0/28px`;t.dispose()});
}
const slides=document.querySelectorAll('[data-r]');
function slide(){slides.forEach(e=>{const v=cut()[e.dataset.r];e.value=v;e.style.setProperty('--p',`calc(13px + (100% - 26px)*${(v+1)/2})`)})}
const grow=$('markS'),growAt=()=>{const v=D().markS[markNow()]||0;grow.value=v;grow.style.setProperty('--p',`calc(13px + (100% - 26px)*${(v+1)/2})`)};
grow.oninput=()=>{const k=markNow(),v=Math.abs(+grow.value)<.04?0:+grow.value;if(!k)return;D().markS={...D().markS,[k]:v};dolls[S.sel].slide(k,D().marks[k],v);dirty=true;growAt()};grow.onchange=()=>{refresh();sync()};
slides.forEach(e=>{e.oninput=()=>{const v=+e.value;cut()[e.dataset.r]=Math.abs(v)<.04?0:v;note='';dirty=true;slide()};e.onchange=()=>sync()});
function sift(){
  document.querySelectorAll('[data-k=mark] [data-v]').forEach(e=>{e.hidden=barred(D().animal,e.dataset.v)});
  const all=seek.theme==='all';document.querySelectorAll('.flt').forEach(f=>{f.classList.toggle('on',!all);f.firstChild.textContent=all?'컨셉':seek.theme;f.lastChild.value=seek.theme});
  for(const[t,k]of[['wear',seek.wear],['acc',seek.acc]]){const b=document.querySelector(`[data-k=${k}]`),box=document.querySelector(`[data-tab=${t}]`);let n=0;b.querySelectorAll('button[data-v]').forEach(x=>{const v=x.dataset.v,ok=!v||v==='none'||all||tagsOf(v).has(seek.theme);x.hidden=!ok;if(ok&&v&&v!=='none')n++});box.querySelector('[data-none]').hidden=n>0||t==='wear'&&off(k)}
  const o=off(seek.wear);$('noWear').hidden=!o;if(o)$('noWear').textContent='지금 입은 상의가 한 벌 옷이라 하의가 따로 없어요.';
  const dot=(k,f)=>document.querySelectorAll(`[data-k=${k}] [data-v]`).forEach(b=>{const n=f(b.dataset.v),t=b.textContent;b.classList.toggle('dot',n>0);if(n>0){b.dataset.n=n;b.setAttribute('aria-label',`${t} ${n}개`)}else{delete b.dataset.n;b.removeAttribute('aria-label')}});
  dot('kindwear',k=>+(!off(k)&&wornOf(D(),k)!=='none'));dot('kindacc',k=>inPlace(+k.slice(3)).length);dot('kindprop',k=>[...document.querySelectorAll(`[data-k=${k}] [data-v]`)].filter(b=>b.dataset.v&&BIND[k].has(b.dataset.v)).length);dot('kindlook',k=>k==='mark'?Object.keys(D().marks).length:0);
}
document.querySelectorAll('.flt select').forEach(e=>e.onchange=()=>{seek.theme=e.value;sync();top0()});document.querySelectorAll('[data-all]').forEach(e=>e.onclick=()=>{seek.theme='all';sync()});
addEventListener('speak',()=>{sync();resize()});
{const w=$('world'),l=$('lands'),open=v=>{l.hidden=!v;w.setAttribute('aria-expanded',v)};w.onclick=()=>open(l.hidden);
addEventListener('speak',()=>{if(!l.hidden){const back=l.contains(document.activeElement);open(false);if(back)w.focus()}});
addEventListener('pointerdown',e=>{if(!l.hidden&&!$('globe').contains(e.target))open(false)},true);
$('globe').addEventListener('focusout',e=>{if(e.relatedTarget&&!$('globe').contains(e.relatedTarget))open(false)});
addEventListener('keydown',e=>{if(e.key==='Escape'&&!l.hidden){open(false);w.focus()}})}
document.fonts.ready.then(()=>foot());
let hintT=0;const SHEET=matchMedia('(max-width:559px),(max-width:820px) and (min-height:501px)');
function sync(smooth){
  document.body.dataset.step=S.step;document.body.classList.toggle('one',S.one);$('last').textContent=S.one?'사진':'네컷';
  $('steps').querySelectorAll('button').forEach(b=>{b.toggleAttribute('aria-current',b.dataset.s===S.step);b.disabled=b.dataset.s==='strip'&&!done()});
  for(const k of['dress','shoot','strip'])$(k).hidden=S.step!==k;
  $('who').hidden=S.step==='strip'||intro()||S.step==='shoot'&&S.n<2;
  const on=document.activeElement,back=on?.closest?.('#who')&&(on.id||on.dataset.i);
  $('who').innerHTML=live().map(i=>{const d=S.dolls[i];return`<button class="av" data-i="${i}" aria-pressed="${i===S.sel}" aria-label="${i+1}번째 인형, ${ANIMALS.find(a=>a[0]===d.animal)[1]}" style="color:${d.fur||own(d)[2]};--cut:${lum(d.fur||own(d)[2])<.12?'#fff':'#3a2f33'}">${head(d.animal)}</button>`}).join('')+(S.step!=='dress'?'':(S.n<4?`<button class="sq" id="add" aria-label="친구 추가" title="친구 추가">${ico('plus')}${S.n<2?'친구 추가':''}</button>`:'')+(S.n>1?`<button class="sq" id="less" aria-label="고른 친구 빼기" title="고른 친구 빼기">${ico('minus')}</button>`:''));
  if(back)($(back)||$('who').querySelector(`[data-i="${back}"]`))?.focus();
  for(const p in PAGES){$(p).querySelectorAll('[data-t]').forEach(b=>b.setAttribute('aria-selected',b.dataset.t===tab[p]));$(p).querySelectorAll('[data-tab]').forEach(e=>e.classList.toggle('off',e.dataset.tab!==tab[p]))}
  if(eyed!==D()){eyed=D();seek.iris='both'}
  if((D().iris||null)!==(irisR(D())||null)&&seek.iris==='both')seek.iris='left';
  for(const r of ALL)if(r.if_)document.querySelector(`[data-row=${r.k}]`).hidden=!r.if_();
  sift();{const e=document.querySelectorAll('.orb');e[0].parentNode.hidden=seek.iris==='both';[D().iris,irisR(D())].forEach((c,n)=>e[n].firstChild.style.background=c||BIND.iris.base())}
  for(const b of boxes){
    const o=BIND[b.dataset.k],cur=o.get?.();let hit=false;
    const sel=b.querySelector('select');if(sel){sel.value=cur;if(sel.selectedIndex<0)sel.value='?';sel.previousSibling.textContent=sel.options[sel.selectedIndex]?.text||'';sel.setAttribute('aria-label',b.getAttribute('aria-label'))}
    if(b.dataset.k==='color')firstly(b.querySelector('.now'),String(cur));
    b.querySelectorAll('[data-v]').forEach(x=>{const on=o.has?o.has(x.dataset.v):x.dataset.v.toLowerCase()===String(cur).toLowerCase();hit||=on;x.setAttribute('aria-pressed',on)});
    const mine=b.querySelector('.own');if(mine){mine.setAttribute('aria-pressed',!hit);const v=cur||o.base?.();if(HEX.test(v))mine.querySelector('input').value=v}
    if(o.base)b.querySelector('[data-v=""] i').style.background=o.base();
    if(b.clientWidth&&!o.has)reveal(b,smooth);
  }
  if(S.step==='dress')for(const[n,[,...s]]of PLACES.entries()){const on=inPlace(n),b=document.querySelector(`[data-k=acc${n}]`);b?.querySelectorAll('.ic').forEach(x=>{const v=x.dataset.v,t=v&&slotOf(v),add=!!v&&!on.some(a=>slotOf(a)===t)&&(on.length>0||n!==3&&t!==s[0]);x.classList.toggle('add',add);add?x.title='같이 낄 수 있어요':x.removeAttribute('title')})}
  {const a=moveNow();$('hint').hidden=!hinted||!a&&!at('look','look','mark')()||!a&&(!markNow()||markNow()==='shade');if(!$('hint').hidden&&!hintT&&SHEET.matches)hintT=setTimeout(()=>{hintT=0;hinted=false;sync()},3500);document.querySelector('[data-k=move] [data-v=""]').hidden=!D().move[a]}if(markNow())document.querySelector('[data-row=markColor] h3').textContent=markOf(markNow())[1];{const k=at('look','look','mark')()&&markNow(),d=k==='shade';$('grow').hidden=!k;if(k){const[a,,b]=grow.parentNode.children;a.textContent=d?'옅게':'작게';b.textContent=d?'진하게':'크게';grow.setAttribute('aria-label',markOf(k)[1]+(d?' 진하기':' 크기'));growAt()}}patterns();{const a=accNow();if(a)document.querySelector('[data-row=accColor] h3').textContent=accOf(a)[1]}
  $('cuts').querySelectorAll('button').forEach((b,i)=>{const c=S.cuts[i];b.hidden=i>=used().length;b.setAttribute('aria-pressed',i===S.cut);b.classList.toggle('has',!!c.photo);b.style.backgroundImage=c.photo?`url(${c.url})`:''});
  $('dateRow').hidden=F.dateOn!=='on';slide();{const far=S.step==='shoot'&&moved3(cut());paint($('front'),'center',far?'처음 위치로':'정면으로',true);document.querySelector('.mid').disabled=!far&&Math.abs(cut().yaw)<.05&&Math.abs(cut().pitch-.07)<.05;$('front').hidden=S.step!=='dress'||intro()||!far&&Math.abs(turn().yaw)<.05&&Math.abs(turn().pitch-.07)<.05}$('intro').hidden=!intro();$('party').hidden=S.step!=='dress';$('grip').hidden=S.step!=='shoot';$('party').classList.toggle('on',!!party);$('partyT').textContent=party?DANCES.find(d=>d[0]===party)[1]:'춤추기';$('party').setAttribute('aria-label',party?`${$('partyT').textContent} 추는 중, 눌러서 다음 춤`:'춤추기');
  $('paper').hidden=S.step!=='strip';$('tools').hidden=!penOn();{const m=pen.marks[lay()];$('undo').disabled=!m.length;$('wipe').disabled=!m.length||m.at(-1).wipe}foot();
}
let note='';
function foot(){
  document.querySelectorAll('nav button').forEach(b=>slim.matches?b.setAttribute('aria-label',b.dataset.s==='strip'?'다음':'뒤로'):b.removeAttribute('aria-label'));
  if(intro())return;window.settle();seat();const g=$('go'),s=$('sub'),z=$('fresh'),same=isFresh(),b=running(),m=slim.matches,some=used().some(c=>c.photo);s.hidden=false;
  z.hidden=S.step!=='dress'||same&&!kept[D().home];if(!z.hidden)paint(z,same?'undo':'retry',same?'되돌리기':'초기화'),z.title=same?'이 친구 초기화 되돌리기':'이 친구 초기화',z.setAttribute('aria-label',z.title);
  if(S.step==='dress'){paint(s,'dice','랜덤');paint(g,m?'next':'camera',m?'다음':'촬영하러 가기')}
  else if(S.step==='shoot'){
    if(b){s.hidden=true;paint(g,'stop','멈추기',m)}
    else if(done()){s.hidden=m;paint(s,'photo',S.one?'사진 보기':'네컷 보기',true);paint(g,'camera',S.one?'다시 찍기':'이 컷 다시 찍기',m)}
    else{s.hidden=m||!some;paint(s,'retry','처음부터');paint(g,'camera',some?'이어서 찍기':'촬영 시작',m)}
  }else{paint(s,'retry','다시 하기',true);paint(g,'save',m?'저장':'이미지 저장')}
  $('anew').hidden=S.step!=='shoot'||b||S.one||!(m?some:done());if(m)paint($('anew'),'retry','모두 다시 찍기',true);else if($('anew').dataset.h){delete $('anew').dataset.h;$('anew').className='';$('anew').textContent='모두 다시 찍기'}
  window.settle();z.style.left=m&&S.step==='dress'?s.offsetLeft+s.offsetWidth+8+'px':'';
  $('msg').textContent=note||(S.step==='shoot'&&!b&&!m?(S.one?'':done()?'컷을 눌러 다시 찍을 수 있어요.':''):'');
}
const SLIP=$('slip'),SHORT=matchMedia('(max-height:500px)'),PANES=[$('panel'),...document.querySelectorAll('[data-tab]')];
let slipT=0,slipK='';
function flash(ms){SLIP.classList.add('on');clearTimeout(slipT);slipT=setTimeout(()=>SLIP.classList.remove('on'),ms)}
function slip(ev){
  const e=slim.matches||SHORT.matches?PANES.find(p=>p.clientHeight&&p.scrollHeight-p.clientHeight>4&&getComputedStyle(p).overflowY==='auto'):null,far=e?e.scrollHeight-e.clientHeight:0;
  for(const p of PANES)p.style.setProperty('--more',p===e&&e!==$('panel')?Math.max(0,Math.min(30,far-e.scrollTop))+'px':'0px');
  SLIP.hidden=!e;if(!e||intro()||!$('hall').hidden){slipK='';if(!e)return}
  const r=e.getBoundingClientRect(),big=e===$('panel'),s=[...e.querySelectorAll('.subs')].find(x=>x.offsetHeight&&getComputedStyle(x).position==='sticky'),t=(s?s.offsetHeight:0)+(big?20:6),h=r.height-t-8-(big?$('foot').offsetHeight:0),over=Math.max(0,-e.scrollTop,e.scrollTop-far),n=Math.max(8,Math.min(52,Math.max(24,h*e.clientHeight/e.scrollHeight),h*.5)-over),b=SLIP.firstChild;SLIP.hidden=h<20;
  SLIP.style.cssText=`left:${r.right-8}px;top:${r.top+t}px;height:${h}px`;b.style.height=n+'px';b.style.transform=`translateY(${Math.max(0,Math.min(1,e.scrollTop/far))*(h-n)}px)`;
  const k=[S.step,tab[S.step],...[...e.querySelectorAll('.subs [aria-pressed=true]')].filter(x=>x.offsetParent).map(x=>x.dataset.v)].join();
  if(ev?.type==='scroll'&&ev.target===e)flash(700);else if(k!==slipK&&!intro()&&$('hall').hidden)flash(1100);if(!intro()&&$('hall').hidden)slipK=k;
}
{const o=new ResizeObserver(()=>slip());for(const e of[...PANES,...document.querySelectorAll('[data-tab]>*')])o.observe(e);$('panel').addEventListener('scroll',slip,{passive:true,capture:true});addEventListener('resize',slip)}
const top0=()=>{$('panel').scrollTop=0;document.querySelectorAll('[data-tab]').forEach(e=>{e.scrollTop=0})};
const put=(e,home,first)=>{if(e.parentNode!==home)first?home.prepend(e):home.append(e)},REEL=document.querySelector('.reel'),SAY=document.querySelector('.say'),HEAD=document.querySelector('header');
function seat(){
  const m=slim.matches,k=S.step==='shoot',foot=$('foot');
  put($('who'),k?REEL:$('stage'));put($('mode'),m?HEAD:REEL);put($('anew'),m?HEAD:SAY);
  if(m){put($('go'),k?$('rail'):HEAD);put($('sub'),k?HEAD:$('stage'));put($('fresh'),$('stage'));if(k&&$('go').previousSibling!==$('grip'))$('grip').after($('go'));$('mode').hidden=!k}
  else{$('mode').hidden=false;put($('sub'),foot);put($('fresh'),foot);if($('go').parentNode!==foot||$('fresh').nextSibling!==$('go'))foot.append($('fresh'),$('go'))}
  const fr=document.querySelector('[data-row=focus]');if(m)put(fr,$('stage'));else put(fr,document.querySelector('[data-tab=pen]'));{const c=$('panel').closest('.app').classList;c.toggle('draw',m&&penOn());if(S.step!=='strip')c.remove('low')}$('kit').hidden=!m;$('kit').innerHTML=svg(NIBPIC[BIND.brush.get()]);
  $('rail').hidden=!k;$('stage').style.setProperty('--sky',S.step==='dress'?S.bg:'');
}
const APP=document.querySelector('.app'),opened=()=>S.step==='strip'?!APP.classList.contains('low'):APP.classList.contains('tall');
const stretch=v=>{const strip=S.step==='strip';APP.classList.toggle('tall',v&&!strip);APP.classList.toggle('low',strip&&!v);$('pull').setAttribute('aria-expanded',v);$('pull').setAttribute('aria-label',v?'패널 접기':'패널 펼치기')};
{let y=0,did=false;const p=$('pull');p.onpointerdown=e=>{y=e.clientY;did=false;p.setPointerCapture(e.pointerId)};p.onpointermove=e=>{if(!p.hasPointerCapture(e.pointerId)||did||Math.abs(e.clientY-y)<24)return;did=true;stretch(e.clientY<y)};p.onclick=()=>{if(did){did=false;return}stretch(!opened())}}
$('kit').onclick=()=>stretch(!opened());$('stage').addEventListener('pointerdown',e=>{if(slim.matches&&penOn()&&!e.target.closest('button'))stretch(false)});
hops.onchange=()=>sync();slim.onchange=()=>{stretch(false);sync();resize()};
function change(k,v,smooth){
  note='';
  BIND[k].set(v);if(k.startsWith('kind')){if(k==='kindwear')seek.paint='color';sync(smooth);if(!['kindpaint','kindiris'].includes(k))top0();return}
  if(['ink','nib','focus','brush'].includes(k)){fit(k==='focus');sync(smooth);return}
  if(k==='bg')freshen();else if(S.step!=='strip')refresh();else compose();sync(smooth);
}
const home=()=>{Object.assign(seek,FIRST);boxes.forEach(b=>{b.scrollLeft=0})};
function go(step){
  if(running())stop();note='';if(step==='strip'&&!done())return;S.step=step;S.sel=0;home();if(step==='dress')tab.dress='animal';if(step==='shoot'){S.cut=0;tab.shoot='pose'}if(step==='strip'){tab.strip='pen';pen.focus=slim.matches&&!S.one?'1':'all'}
  stretch(false);if(step!=='dress')freshen(()=>{if(S.step==='strip')compose()});sync();if(step==='strip')compose();else{resize();refresh()}
  top0();
}
const pick=a=>a[Math.floor(Math.random()*a.length)];
$('steps').onclick=e=>{const b=e.target.closest('button');if(b)go(b.dataset.s)};
document.querySelectorAll('.tabs').forEach(t=>t.onclick=e=>{const b=e.target.closest('button');if(b&&S.step==='strip'&&slim.matches)stretch(tab.strip===b.dataset.t?!opened():b.dataset.t!=='pen');if(b&&(tab[S.step]!==b.dataset.t||S.step!=='strip')){const p=penOn();tab[S.step]=b.dataset.t;note='';home();sync();if(S.step==='strip'){fit(true);if(p!==penOn())compose()}top0()}});
$('who').onclick=e=>{
  const b=e.target.closest('button');if(!b)return;
  if(b.id==='add')S.sel=S.n++;
  else if(b.id==='less'){for(const a of[S.dolls,...S.cuts.flatMap(c=>[c.pose,c.face,c.prop,c.gaze,...(c.snap?[c.snap.pose,c.snap.face,c.snap.prop,c.snap.gaze]:[])])])a.push(a.splice(S.sel,1)[0]);S.n--;S.sel=Math.min(S.sel,S.n-1)}
  else S.sel=+b.dataset.i;
  refresh();sync(true);
};
$('cuts').onclick=e=>{const b=e.target.closest('button');if(b){S.cut=+b.dataset.i;refresh();sync(true)}};
$('party').onclick=()=>{const k=DANCES.findIndex(d=>d[0]===party);party=DANCES[k+1]?.[0]||'';refresh();sync()};
$('front').onclick=()=>{Object.assign(turn(),{yaw:0,pitch:.07,zoom:0,px:0,py:0});dirty=true;sync()};
$('go').onclick=()=>{
  if(S.step==='dress')go('shoot');
  else if(S.step==='shoot'){if(running())stop();else if(done())shoot([S.cut]);else shoot(used().map((c,i)=>c.photo?-1:i).filter(i=>i>=0))}
  else if(performance.now()-landed>700)save();
};
const redo=step=>{S.cuts.forEach(c=>{c.photo=c.snap=null});for(const k in pen.marks)pen.marks[k].length=0;inkG.clearRect(0,0,inkCv.width,inkCv.height);go(step)};
$('anew').onclick=()=>redo('shoot');
$('again').onclick=e=>{
  const b=e.target.closest('[data-a]');if(!b&&e.target!==$('again'))return;$('again').close();const a=b?.dataset.a;
  if(a==='new')location.reload();else if(a==='shoot')go(a);else if(a)redo(a);
};
const recast=d=>{S.dolls=S.dolls.map((x,i)=>i===S.sel?d:x);refresh();sync(true)};
$('fresh').onclick=()=>{
  const d=D(),h=d.home;if(isFresh()){const old=kept[h];delete kept[h];if(old)recast(old);return}
  $('resetPic').innerHTML=head(d.animal);$('resetPic').style.cssText=`color:${d.fur||own(d)[2]};--cut:${lum(d.fur||own(d)[2])<.12?'#fff':'#3a2f33'}`;$('resetP').textContent='털색, 얼굴, 옷, 장식이 모두 처음으로 돌아가요.'+(S.n>1?' 다른 친구는 그대로예요.':'');$('reset').showModal();
};
$('reset').onclick=e=>{const b=e.target.closest('[data-a]');if(!b&&e.target!==$('reset'))return;$('reset').close();if(b?.dataset.a){const h=D().home;kept[h]=D();recast(structuredClone(FRESH[h]))}};
$('sub').onclick=()=>{
  if(S.step==='dress'){
    const p=ACCS.filter(()=>Math.random()<.1).map(x=>x[0]),mix=()=>Math.random()<.7?'plain':pick(PATTERNS)[0],set=Math.random()<.4?pick(pick(SETS)[1])[1]:null;
    seek.iris='both';Object.assign(D(),{animal:pick(ANIMALS)[0],irisR:undefined,fur:Math.random()<.6?null:pick(FURN)[1],coat:false,ear:null,marks:{},markC:{},markS:{},markU:{},move:{},iris:Math.random()<.75?null:pick(IRIS)[1],eye:pick(EYES)[0],...(set?{...set}:{top:pick(TOPS.slice(1))[0],outer:Math.random()<.65?'none':pick(OUTERS.slice(1))[0],bottom:pick(BOTTOMS.slice(1))[0],color:pick(PJC)[1],color2:pick(PJC)[1],color3:pick(PJC)[1],pattern:pick(PATTERNS)[0],pattern2:mix(),pattern3:mix(),sock:Math.random()<.7?'none':pick(SOCKS.slice(1))[0],color4:pick(PJC)[1],pattern4:mix(),shoe:Math.random()<.5?'none':pick(SHOES.slice(1))[0],color6:pick(PJC)[1],pattern6:'plain',glove:Math.random()<.85?'none':pick(GLOVES.slice(1))[0],color5:pick(PJC)[1],pattern5:'plain',sleeve:Math.random()<.5?'down':'roll'}),acc:[...(set?.acc||[]),...p].filter((x,i,a)=>a.findIndex(y=>slotOf(y)===slotOf(x))===i),accC:{...set?.accC}});refresh();sync(true)}
  else if(S.step==='shoot'){if(done())go('strip');else{S.cuts.forEach(c=>{c.photo=c.snap=null});shoot(used().map((_,i)=>i))}}
  else $('again').showModal()
};
let drag=null,markDrag=null;const ray=new THREE.Raycaster();
const cv=$('cv'),shine=e=>{const r=cv.getBoundingClientRect();ray.setFromCamera(new THREE.Vector2((e.clientX-r.left)/r.width*2-1,1-(e.clientY-r.top)/r.height*2),cam)};
const pts=new Map(),lim=v=>Math.max(-1,Math.min(1,v));let pinch=null,wheelT=0,haul=false;
const shift=(o,dx,dy)=>{const c=cut();c.px=lim(o.px+dx*2/view.clientWidth/REACH);c.py=lim(o.py-dy*2/view.clientHeight/REACH);dirty=true;slide()};
$('grip').onclick=e=>{const b=e.target.closest('button');if(!b)return;haul=b.dataset.g==='haul';document.querySelectorAll('#grip [aria-pressed]').forEach(x=>x.setAttribute('aria-pressed',x===b));cv.classList.toggle('haul',haul)};
const two=()=>{const[a,b]=[...pts.values()];return{d:Math.max(20,Math.hypot(a.x-b.x,a.y-b.y)),x:(a.x+b.x)/2,y:(a.y+b.y)/2}};
cv.addEventListener('wheel',e=>{if(S.step!=='shoot'||running())return;e.preventDefault();cut().zoom=lim(cut().zoom-Math.max(-60,Math.min(60,e.deltaY))*.0016);dirty=true;slide();clearTimeout(wheelT);wheelT=setTimeout(sync,160)},{passive:false});
cv.onpointerdown=e=>{if(running()||intro())return;pts.set(e.pointerId,{x:e.clientX,y:e.clientY});if(pts.size>1){drag=null;if(S.step==='shoot'&&pts.size===2){const c=cut();pinch={...two(),zoom:c.zoom,px:c.px,py:c.py}}return}if(S.step==='dress'&&dolls[S.sel]){const h=seize(e);if(h){markDrag=h;accSel=h.a;try{cv.setPointerCapture(e.pointerId)}catch{}return}shine(e);const g=dolls[S.sel].grab(ray);if(g){markDrag=g;markSel=g[0];try{cv.setPointerCapture(e.pointerId)}catch{}return}}const t=turn();drag={x:e.clientX,y:e.clientY,yaw:t.yaw,pitch:t.pitch,px:t.px,py:t.py,far:0,haul:haul&&S.step==='shoot'};try{cv.setPointerCapture(e.pointerId)}catch{}};
const seize=e=>dolls[S.sel].seize([[0,0],[9,0],[-9,0],[0,9],[0,-9],[6,6],[-6,6],[6,-6],[-6,-6]].map(([x,y])=>{shine({clientX:e.clientX+x,clientY:e.clientY+y});const r=new THREE.Raycaster();r.ray.copy(ray.ray);return r}));
const slideTo=e=>{shine(e);if(markDrag.a){dolls[S.sel].pull(markDrag,ray);dirty=true;return}const[k,s]=markDrag,p=dolls[S.sel].touch(ray,k);if(!p)return;const q=[Math.max(-1.7,Math.min(1.7,p[0]*s)),Math.max(-.95,Math.min(1.15,p[1]))];markDrag[2]=q;dolls[S.sel].slide(k,q);dirty=true};
cv.onpointermove=e=>{if(markDrag){slideTo(e);return}if(pts.has(e.pointerId))pts.set(e.pointerId,{x:e.clientX,y:e.clientY});
  if(pinch&&pts.size===2){const p=two(),c=cut();c.zoom=lim(pinch.zoom+Math.log(p.d/pinch.d)/Math.log(ZOOM));shift(pinch,p.x-pinch.x,p.y-pinch.y);return}
  if(!drag)return;const dx=e.clientX-drag.x,dy=e.clientY-drag.y,t=turn();drag.far=Math.max(drag.far,Math.hypot(dx,dy));if(drag.far<6)return;if(drag.haul){shift(drag,dx,dy);return}t.yaw=drag.yaw-dx*.009;t.pitch=Math.max(-.05,Math.min(.9,drag.pitch+dy*.005));dirty=true};
const drop=e=>{pts.delete(e.pointerId);if(markDrag?.a){const{a,q,was}=markDrag;markDrag=null;if(q!==was){D().move={...D().move,[a]:q};hinted=false}refresh();sync();return}if(markDrag){const[k,,q]=markDrag;markDrag=null;if(q){D().marks={...D().marks,[k]:q};hinted=false}refresh();sync();return}if(pinch){if(pts.size<2){pinch=null;sync()}return}if(!drag)return;const t=turn(),tap=drag.far<6;drag=null;if(tap&&e.type==='pointerup'&&S.n>1){const r=cv.getBoundingClientRect();ray.setFromCamera(new THREE.Vector2((e.clientX-r.left)/r.width*2-1,1-(e.clientY-r.top)/r.height*2),cam);const L=live().map(i=>[i,ray.intersectObject(dolls[i].hit)[0]?.distance]).filter(x=>x[1]).sort((a,b)=>a[1]-b[1]);if(L.length){S.sel=L[0][0];refresh()}}t.yaw=Math.atan2(Math.sin(t.yaw),Math.cos(t.yaw));now.yaw=Math.atan2(Math.sin(now.yaw),Math.cos(now.yaw));if(Math.abs(now.yaw-t.yaw)>PI)now.yaw=t.yaw;sync(true)};
cv.onpointerup=cv.onpointercancel=drop;

let job=0,sheet=null;
const M=50,G=26;
function sheetOf(){
  const l=lay(),tall=l!=='grid',B=l==='one'?210:tall?230:250,cols=tall?1:2,rows=used().length/cols;
  return{W:M*2+cols*CW+(cols-1)*G,H:M+rows*CH+(rows-1)*G+B,B,at:i=>[M+(i%cols)*(CW+G),M+Math.floor(i/cols)*(CH+G)]};
}
const inkCv=$('ink'),inkG=inkCv.getContext('2d');let inkOf='',mark=null;
function fit(ease){
  const{W,H,at}=sheetOf(),w=$('stage').clientWidth,h=$('stage').clientHeight,p=$('paper'),on=penOn(),f=on?+pen.focus||0:0,top=slim.matches?66:36,low=(on?66:16)+(slim.matches?14:0);
  let s=Math.min((w-36)/W,(h-top-low)/H),x=(w-W*s)/2,y=top+(h-top-low-H*s)/2;
  if(f){const[a,b]=at(f-1),q=Math.min((w-28)/(CW+44),(h-top-low)/(CH+44));if(q>s){s=q;x=w/2-(a+CW/2)*s;y=slim.matches&&!S.one?top+4-(b-22)*s:top+(h-top-low)/2-(b+CH/2)*s}}
  p.classList.toggle('ease',!!ease);p.classList.toggle('pen',on);Object.assign(p.style,{left:x+'px',top:y+'px',width:W*s+'px',height:H*s+'px'});
  if(inkOf!==lay()){inkOf=lay();inkCv.width=W;inkCv.height=H;pen.marks[inkOf].forEach(m=>stroke(m))}
}
const under=document.createElement('canvas');
function brush(g,m){
  const p=m.pts,w=m.w,line=(c,l)=>{g.strokeStyle=c;g.lineWidth=l;g.beginPath();g.moveTo(...p[0]);if(p.length===1)g.lineTo(p[0][0]+.1,p[0][1]);for(let k=1;k<p.length;k++)g.quadraticCurveTo(...p[k-1],(p[k-1][0]+p[k][0])/2,(p[k-1][1]+p[k][1])/2);g.lineTo(...p.at(-1));g.stroke()};
  g.save();g.lineCap=g.lineJoin='round';
  if(m.brush==='marker'){g.globalAlpha=.45;line(m.color,w*2.6)}
  if(m.brush==='edge'){line(m.color,w*2);line(lum(m.color)>.85?'#4a3a3c':'#ffffff',w)}
  if(m.brush==='neon'){g.shadowColor=m.color;g.shadowBlur=w*2.2;line(m.color,w*1.1);g.shadowBlur=w*.8;line('#ffffff',w*.5)}
  if(m.brush==='dots'){g.setLineDash([.1,w*2.1]);line(m.color,w*1.25)}
  if(m.brush==='heart'||m.brush==='star'){
    const s=w*1.7,step=s*2.5;let left=0;g.fillStyle=g.strokeStyle=m.color;g.lineWidth=s*.22;const stamp=(x,y)=>{g.beginPath();if(m.brush==='heart'){g.moveTo(x,y+s);g.bezierCurveTo(x-s*1.75,y-s*.15,x-s*.85,y-s*1.4,x,y-s*.45);g.bezierCurveTo(x+s*.85,y-s*1.4,x+s*1.75,y-s*.15,x,y+s)}else{for(let i=0;i<10;i++){const a=i*PI/5-PI/2,r=i%2?s*.52:s*1.1;g.lineTo(x+Math.cos(a)*r,y+Math.sin(a)*r)}g.closePath();g.stroke()}g.fill()};
    stamp(...p[0]);left=step;for(let k=1;k<p.length;k++){let[a,b]=p[k-1];const[c,d]=p[k],n=Math.hypot(c-a,d-b);let t=left;while(t<=n){stamp(a+(c-a)*t/n,b+(d-b)*t/n);t+=step}left=t-n}
  }
  g.restore();
}
function live2(m){
  const r=m.w*7,x=m.pts.map(p=>p[0]),y=m.pts.map(p=>p[1]),W=inkCv.width,H=inkCv.height,a=Math.max(0,Math.floor(Math.min(...x)-r)),b=Math.max(0,Math.floor(Math.min(...y)-r)),w=Math.min(W,Math.ceil(Math.max(...x)+r))-a,h=Math.min(H,Math.ceil(Math.max(...y)+r))-b;if(w<=0||h<=0)return;
  inkG.clearRect(a,b,w,h);inkG.drawImage(under,a,b,w,h,a,b,w,h);brush(inkG,m);
}
function stroke(m,from=0){
  if(m.brush){if(m===mark)live2(m);else brush(inkG,m);return}
  if(m.wipe){inkG.clearRect(0,0,inkCv.width,inkCv.height);return}
  const p=m.pts,mid=(a,b)=>[(a[0]+b[0])/2,(a[1]+b[1])/2];inkG.globalCompositeOperation=m.rub?'destination-out':'source-over';inkG.strokeStyle=inkG.fillStyle=m.color;inkG.lineWidth=m.w;inkG.lineCap=inkG.lineJoin='round';
  inkG.beginPath();
  if(p.length===1){inkG.arc(...p[0],m.w/2,0,7);inkG.fill()}
  else{const i=Math.max(1,from);inkG.moveTo(...(i>1?mid(p[i-2],p[i-1]):p[0]));for(let k=i;k<p.length;k++)inkG.quadraticCurveTo(...p[k-1],...mid(p[k-1],p[k]));if(m.end)inkG.lineTo(...p.at(-1));inkG.stroke()}
  inkG.globalCompositeOperation='source-over';
}
const spot=e=>{const r=inkCv.getBoundingClientRect();return[(e.clientX-r.left)/r.width*inkCv.width,(e.clientY-r.top)/r.height*inkCv.height]};
inkCv.onpointerdown=e=>{if(mark||e.button)return;const n=NIBS.find(x=>x[0]===pen.nib);mark={id:e.pointerId,color:pen.color,w:n[2]*(lay()==='grid'?1.2:1),rub:n[0]==='rub',brush:n[0]==='rub'||pen.brush==='pen'?null:pen.brush,pts:[spot(e)]};if(mark.brush){under.width=inkCv.width;under.height=inkCv.height;under.getContext('2d').drawImage(inkCv,0,0)}try{inkCv.setPointerCapture(e.pointerId)}catch{}stroke(mark)};
inkCv.onpointermove=e=>{if(!mark||e.pointerId!==mark.id)return;const n=mark.pts.length,l=e.getCoalescedEvents?.()||[];for(const q of l.length?l:[e]){const p=spot(q),o=mark.pts.at(-1);if(Math.hypot(p[0]-o[0],p[1]-o[1])>2)mark.pts.push(p)}if(mark.pts.length>n)stroke(mark,n)};
inkCv.onpointerup=inkCv.onpointercancel=e=>{if(!mark||e.pointerId!==mark.id)return;mark.end=true;if(mark.pts.length>1||mark.brush)stroke(mark,mark.pts.length-1);pen.marks[lay()].push(mark);mark=null;note='';sync()};
paint($('undo'),'undo','되돌리기',true);paint($('wipe'),'trash','모두 지우기',true);
{document.querySelectorAll('#grip button').forEach(b=>b.insertAdjacentHTML('afterbegin',ico(b.dataset.g)));const m=document.querySelector('.mid');m.innerHTML=ico('center');m.onclick=()=>$('front').onclick()}
document.querySelectorAll('#again [data-i]').forEach(b=>b.insertAdjacentHTML('afterbegin',ico(b.dataset.i)));
$('undo').onclick=()=>{const m=pen.marks[lay()];m.pop();inkG.clearRect(0,0,inkCv.width,inkCv.height);m.forEach(x=>stroke(x));sync()};
$('wipe').onclick=()=>{const w={wipe:true};pen.marks[lay()].push(w);stroke(w);sync()};
async function compose(full){
  fit();const id=++job,{W,H,B,at}=sheetOf();
  const fam=F.font==='hand'?"Gaegu,'Pretendard Variable',Pretendard,sans-serif":"'Pretendard Variable',Pretendard,sans-serif",text=F.text.trim(),date=F.dateOn==='on'&&F.date?F.date.replaceAll('-','. '):'';
  try{await Promise.race([Promise.all([document.fonts.load(`700 80px ${fam}`,text+date+'가')]),wait(1500)])}catch{}
  if(id!==job)return;
  const v=document.createElement('canvas');v.width=W;v.height=H;const g=v.getContext('2d'),dark=lum(F.color)<.3;
  g.fillStyle=F.color;g.fillRect(0,0,W,H);
  used().forEach((c,i)=>{g.drawImage(c.photo,...at(i),CW,CH)});
  const cy=H-B/2+4;g.textAlign='center';g.textBaseline='middle';
  g.fillStyle=dark?'#ffffff':'#1f1a1d';
  let z=F.font==='hand'?104:78;const put=s=>g.font=`700 ${s}px ${fam}`;put(z);while(text&&z>30&&g.measureText(text).width>W-M*2-60)put(z-=4);
  if(text)g.fillText(text,W/2,date?cy-30:cy);
  put(date&&text?(F.font==='hand'?54:40):F.font==='hand'?72:54);if(date){g.globalAlpha=text?.7:1;g.fillText(date,W/2,text?cy+54:cy);g.globalAlpha=1}
  const bare=penOn()&&full!==true;if(!bare)g.drawImage(inkCv,0,0);
  const b=await new Promise(r=>v.toBlob(r,'image/png'));if(id!==job||!b)return;
  if(sheet)URL.revokeObjectURL(sheet.url);sheet={bare,blob:b,url:URL.createObjectURL(b)};$('result').src=sheet.url;
}
const apple=/iP(hone|ad|od)/.test(navigator.userAgent)||/Mac/.test(navigator.userAgent)&&navigator.maxTouchPoints>1,out=$('out');let film=null,round=0;
const pull=()=>{const a=document.createElement('a');a.href=film.url;a.download=film.file.name;document.body.append(a);a.click();a.remove()};
const send=async()=>{try{await navigator.share({files:[film.file]})}catch(e){if(e.name!=='AbortError')pull()}};
async function save(){
  if(out.open)return;if(penOn()||sheet?.bare)await compose(true);if(!sheet||out.open)return;
  const file=new File([sheet.blob],`plush-booth-${F.date||today()}.png`,{type:'image/png'}),can=matchMedia('(pointer:coarse)').matches&&!!navigator.canShare?.({files:[file]}),later=can&&apple;
  film={file,url:URL.createObjectURL(sheet.blob),can,later};$('outPic').src=film.url;
  $('outT').textContent=later?'짜잔, 완성이에요!':'짜잔, 저장했어요!';$('outGo').innerHTML=ico(can&&!later?'share':'save')+(later?'사진 저장':can?'공유하기':'다시 저장');
  out.className='';out.showModal();void out.offsetWidth;out.classList.add('shut');if(!later)pull();try{await $('outPic').decode()}catch{}
  if(still)tada();else if(out.open&&!out.classList.contains('tada')){out.classList.add('run');const id=++round;setTimeout(()=>{if(id===round)tada()},2550)}
}
function tada(){if(!out.open||out.classList.contains('tada'))return;round++;out.classList.remove('run');out.classList.add('tada');$('outGo').focus({preventScroll:true});if(!still)confetti()}
function confetti(){
  const c=$('pop'),g=c.getContext('2d'),r=Math.min(2,devicePixelRatio),W=c.width=innerWidth*r,H=c.height=innerHeight*r,id=round,b=$('outPic').getBoundingClientRect(),hue=['#ff9db0','#ffd978','#ffffff','#f0647a','#b4e0c4'],bits=[];
  for(const s of[-1,1])for(let i=0;i<20;i++){const t=-PI/2+s*(.2+Math.random()*.8),v=(9+Math.random()*13)*r;bits.push({x:(s<0?b.left:b.right)*r,y:(b.top+b.height*.45)*r,vx:Math.cos(t)*v,vy:Math.sin(t)*v,w:(5+Math.random()*4)*r,a:(Math.random()-.5)*.9,p:Math.random()*7,c:hue[i%5],h:i%3===0})}
  const t0=performance.now();let last=t0;(function tick(now){if(id!==round||!out.open){g.clearRect(0,0,W,H);return}const k=Math.min(3,Math.max(0,now-last)/16.7),age=now-t0;last=now;g.clearRect(0,0,W,H);g.globalAlpha=Math.min(1,Math.max(0,(3400-age)/800));
    for(const q of bits){q.vx*=.955**k;q.vy=Math.min(1.7*r,(q.vy+.3*r*k)*.965**k);q.x+=(q.vx+Math.sin(age/420+q.p)*.5*r)*k;q.y+=q.vy*k;const w=q.w;g.fillStyle=q.c;g.beginPath();
      if(q.h){g.save();g.translate(q.x,q.y);g.rotate(q.a+Math.sin(age/420+q.p)*.25);g.moveTo(0,w);g.bezierCurveTo(-w*1.7,-w*.1,-w*.8,-w*1.25,0,-w*.4);g.bezierCurveTo(w*.8,-w*1.25,w*1.7,-w*.1,0,w);g.fill();g.restore()}else{g.arc(q.x,q.y,w*.6,0,7);g.fill()}}
    if(age<3400)requestAnimationFrame(tick);else g.clearRect(0,0,W,H)})(t0);
}
$('outGo').onclick=()=>film.can?send():pull();
out.onclick=e=>{if(e.target.closest('[data-x]'))leave();else if(!out.classList.contains('tada'))tada()};
const leave=async()=>{if(!out.classList.contains('shut'))return;round++;out.classList.remove('shut');if(!still)await wait(430);out.close()};out.oncancel=e=>{e.preventDefault();leave()};
out.onclose=()=>{round++;const u=film?.url;film=null;$('outPic').removeAttribute('src');setTimeout(()=>URL.revokeObjectURL(u),30000);if(penOn())compose()};
$('pic').onchange=e=>{const f=e.target.files[0];e.target.value='';if(f)usePic(f)};
$('text').oninput=e=>{F.text=e.target.value;compose()};
$('date').value=F.date;$('date').onchange=e=>{F.date=e.target.value;compose()};

$('intro').onscroll=()=>{dirty=true};
const begin=()=>{S.step='dress';sync();resize();refresh();dolls.forEach(d=>d.step(1))};
$('enter').onclick=async()=>{
  const h=$('hall'),app=document.querySelector('.app');if(still){begin();return}if(!h.hidden)return;
  h.hidden=false;app.inert=true;void h.offsetWidth;h.classList.add('on');await wait(620);begin();h.classList.add('hi');
  await Promise.race([wait(1700),new Promise(r=>h.onclick=r)]);for(let i=0;i<40&&waiting;i++)await wait(100);
  h.classList.remove('hi');await wait(140);h.classList.remove('on');app.inert=false;h.style.pointerEvents='none';await wait(600);h.hidden=true;slip();
};
const early=live().map(i=>fetchDoll(S.dolls[i]).then(()=>{if(intro()&&window.pageReady)greet()}));early.slice(1).forEach(p=>p.catch(()=>{}));
await Promise.all([loadFaces(),early[0]]);await Promise.race([Promise.allSettled(early),wait(2500)]);
sync();refresh();resize();{const t=setInterval(()=>{if(!intro())return clearInterval(t);if(!still){beat++;greet()}},2600)}requestAnimationFrame(loop);
{const i=new Image();i.src='models/thumbs.webp';i.decode().catch(()=>{}).then(()=>document.body.classList.add('pics'))}
window.pageReady=true;$('load').classList.add('done');setTimeout(()=>$('load').hidden=true,320);if(!still)[0,1,2].forEach(i=>setTimeout(()=>{up=i;if(intro())greet()},340+i*140));

addEventListener('pageshow',e=>{if(e.persisted)location.reload()});
if('scrollRestoration'in history)history.scrollRestoration='manual';

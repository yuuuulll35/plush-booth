{
  const WORDS=/*WORDS*/,TONGUES=['ko','en','ja','zh'],ATTRS=['aria-label','title','placeholder','alt'],KEY='plush-lang',seen=new WeakMap();
  const kept=()=>{try{return localStorage.getItem(KEY)}catch{return null}};
  const native=()=>(navigator.languages||[navigator.language]).map(l=>l.slice(0,2).toLowerCase()).find(l=>TONGUES.includes(l))||'en';
  let lang=TONGUES.includes(kept())?kept():native();
  const RULES=[
    [/^(\d)번째 인형, (.+)$/,(n,a)=>[`Plushie ${n}, ${a}`,`${n}番目のぬいぐるみ、${a}`,`第${n}只玩偶，${a}`]],
    [/^(\d)번째? 컷$/,n=>[`Shot ${n}`,`${n}カット目`,`第${n}格`]],
    [/^(.+) (\d+)개$/,(a,n)=>[`${a}, ${n}`,`${a} ${n}個`,`${a} ${n}个`]],
    [/^(.+) 추는 중, 눌러서 다음 춤$/,a=>[`Dancing ${a}, tap for the next dance`,`${a}ダンス中、押すと次のダンス`,`正在跳${a}，点击换下一支舞`]],
    [/^(.+) 진하기$/,a=>[`${a} strength`,`${a}の濃さ`,`${a}浓度`]],
    [/^(.+) 크기$/,a=>[`${a} size`,`${a}の大きさ`,`${a}大小`]],
    [/^(.+요\.) (다른 .+)$/,(a,b)=>[`${a} ${b}`,a+b,a+b]],
    [/^(.+) (원래 색|직접 고르기)$/,(a,b)=>[`${a}: ${b}`,`${a}：${b}`,`${a}：${b}`]],
    [/^(.+) (#[0-9a-f]{6}|[가-힣]+)$/,(a,b)=>[`${a}: ${b}`,`${a}：${b}`,`${a}：${b}`]]
  ];
  const say=s=>{
    if(lang==='ko'||!/[가-힣]/.test(s))return s;
    const at=TONGUES.indexOf(lang)-1,k=s.trim();let w=WORDS[k]?.[at];
    if(!w)for(const[r,f]of RULES){const m=r.exec(k);if(m){w=f(...m.slice(1).map(say))[at];break}}
    return w?s.replace(k,()=>w):s;
  };
  const turn=(o,k,now,put)=>{
    let all=seen.get(o);if(!all&&!/[가-힣]/.test(now||''))return;if(!all)seen.set(o,all={});
    if(now===null){delete all[k];return}
    const r=all[k]?.out===now?all[k]:all[k]={src:now};r.out=say(r.src);if(r.out!==now)put(r.out);
  };
  const text=n=>{if(!/^(SCRIPT|STYLE)$/.test(n.parentNode?.nodeName))turn(n,'text',n.data,v=>{n.data=v})};
  const attr=(e,a)=>turn(e,a,e.getAttribute(a),v=>e.setAttribute(a,v));
  const walk=n=>{
    if(n.nodeType===3)return text(n);if(n.nodeType!==1)return;
    for(const e of[n,...n.querySelectorAll('*')]){for(const a of ATTRS)attr(e,a);for(const c of e.childNodes)if(c.nodeType===3)text(c)}
  };
  const read=l=>{for(const m of l){if(m.type==='childList')m.addedNodes.forEach(walk);else if(m.type==='characterData')text(m.target);else attr(m.target,m.attributeName)}};
  const watch=new MutationObserver(read);
  const mark=()=>{document.documentElement.lang=lang==='zh'?'zh-CN':lang;document.querySelectorAll('[data-lang]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.lang===lang))};
  window.settle=()=>read(watch.takeRecords());
  window.speak=l=>{lang=l;mark();walk(document.body);window.settle();dispatchEvent(new Event('speak'))};
  watch.observe(document.documentElement,{subtree:true,childList:true,characterData:true,attributes:true,attributeFilter:ATTRS});
  mark();document.addEventListener('DOMContentLoaded',mark);
  document.addEventListener('click',e=>{const b=e.target.closest?.('[data-lang]');if(!b)return;try{localStorage.setItem(KEY,b.dataset.lang)}catch{}window.speak(b.dataset.lang)});
}

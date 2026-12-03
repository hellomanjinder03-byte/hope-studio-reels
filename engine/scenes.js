function phoneShell(inner,top=560){return `<div id="ph" class="abs" style="left:290px;top:${top}px;width:500px;height:900px;border-radius:72px;background:#1B1B1B;padding:14px;box-sizing:border-box;box-shadow:0 50px 120px rgba(0,0,0,.6),0 0 0 1px rgba(255,255,255,.08) inset">
<div style="position:relative;width:100%;height:100%;border-radius:60px;background:#000;overflow:hidden;font-family:Archivo;color:${WH}">
<div style="position:absolute;top:16px;left:50%;transform:translateX(-50%);width:130px;height:38px;border-radius:22px;background:#0E0E0E;z-index:9"></div>${inner}</div></div>`}
function rows(list,hiIdx,id){return list.map((r,i)=>`<div ${i===hiIdx?`id="${id}"`:''} style="display:flex;justify-content:space-between;align-items:center;padding:24px 26px;border-bottom:1px solid #1C1C1C;font-size:24px;${i===hiIdx?'':'color:#C9C6C0'}"><span>${r}</span><span style="color:#555">›</span></div>`).join('')}
function tapDot(id){return `<div id="${id}" style="position:absolute;width:70px;height:70px;border-radius:50%;background:rgba(255,255,255,.25);border:3px solid #fff;opacity:0;z-index:8;pointer-events:none"></div>`}
// ---------- VIDEO 1: AI label update ----------
const AI_TOGGLE={d:5.2,build(){R.innerHTML=chrome()+`
<div id="cap" class="abs disp" style="left:80px;right:80px;top:360px;font-size:84px;opacity:0">What to do <span class="or">now</span></div>
<div id="cap2" class="abs" style="left:80px;right:80px;top:460px;font-size:38px;color:#C9C6C0;opacity:0">Made it with AI and it looks real? Label it.</div>
${phoneShell(`<div style="padding:84px 26px 0"><div style="display:flex;justify-content:space-between;font-size:22px;color:${GR}"><span>‹</span><b style="color:${WH};font-size:24px">Advanced settings</b><span></span></div>
<div style="margin-top:40px;border-top:1px solid #1C1C1C">
<div style="padding:26px 0;border-bottom:1px solid #1C1C1C;font-size:24px;color:#C9C6C0">Hide like counts</div>
<div style="padding:26px 0;border-bottom:1px solid #1C1C1C;font-size:24px;color:#C9C6C0">Turn off commenting</div>
<div id="airow" style="padding:26px 0;border-bottom:1px solid #1C1C1C;display:flex;justify-content:space-between;align-items:center;font-size:26px;font-weight:600"><span>Add AI label</span><span id="tg" style="position:relative;width:86px;height:50px;border-radius:999px;background:#3A3A3A"><span id="kn" style="position:absolute;top:5px;left:5px;width:40px;height:40px;border-radius:50%;background:#fff"></span></span></div>
<div style="padding:18px 0;font-size:19px;line-height:1.45;color:${GR}">We require you to label certain realistic content that's made with AI.</div></div></div>${tapDot('tap')}`,620)}
<div id="note" class="abs mono" style="left:80px;right:80px;top:1560px;font-size:20px;color:${GR};opacity:0">Find it when you post, under advanced settings. Wording can vary by app version.</div>`},
 f(t){fadeIn('cap',t,0,.4);fadeIn('cap2',t,.3,.8);const p=eo(seg(t,.2,.9));$('ph').style.transform=`translateY(${(1-p)*300}px)`;$('ph').style.opacity=p;
  const on=seg(t,2.1,2.4);$('tg').style.background=on>0.5?OR:'#3A3A3A';$('kn').style.left=(5+36*eo(on))+'px';
  const tp=$('tap');tp.style.left='370px';tp.style.top='405px';tp.style.opacity=t>1.6&&t<2.6?1-seg(t,2.1,2.6):0;tp.style.transform=`scale(${1+.4*seg(t,2.1,2.6)})`;
  $('airow').style.background=t>2.2?'rgba(255,90,31,.12)':'transparent';fadeIn('note',t,2.6,3.1)}};
// ---------- VIDEO 2: upload at highest quality ----------
const STEPS={d:9,build(){
 const prof=`<div class="scr" id="s0" style="position:absolute;inset:0;padding:80px 0 0"><div style="display:flex;justify-content:space-between;align-items:center;padding:0 26px;font-size:24px;font-weight:700"><span>yourbrand</span><span id="menu" style="display:flex;flex-direction:column;gap:6px"><i style="width:30px;height:3px;background:#fff;display:block"></i><i style="width:30px;height:3px;background:#fff;display:block"></i><i style="width:30px;height:3px;background:#fff;display:block"></i></span></div>
 <div style="display:flex;gap:26px;align-items:center;padding:28px 26px"><span style="width:110px;height:110px;border-radius:50%;background:#2A2A2A"></span><div style="display:flex;gap:26px;font-size:18px;color:${GR}"><span><b style="display:block;color:#fff;font-size:24px">96</b>posts</span><span><b style="display:block;color:#fff;font-size:24px">1,208</b>followers</span></div></div>
 <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:3px">${Array.from({length:12},(_,i)=>`<div style="aspect-ratio:4/5;background:${['#2A2A2A','#1E1E1E','#333'][i%3]}"></div>`).join('')}</div></div>`;
 const menu=`<div class="scr" id="s1" style="position:absolute;inset:0;padding:80px 0 0;background:#000"><div style="padding:0 26px 18px;font-size:24px;font-weight:700">Menu</div>${rows(['Settings and privacy','Your activity','Archive','Saved','Close friends'],0,'r1')}</div>`;
 const sett=`<div class="scr" id="s2" style="position:absolute;inset:0;padding:80px 0 0;background:#000"><div style="padding:0 26px 18px;font-size:24px;font-weight:700">‹ Settings and privacy</div>${rows(['Notifications','Time management','Archiving and downloading','Accessibility','Media quality','Language'],4,'r2')}</div>`;
 const mq=`<div class="scr" id="s3" style="position:absolute;inset:0;padding:80px 0 0;background:#000"><div style="padding:0 26px 18px;font-size:24px;font-weight:700">‹ Media quality</div>
 <div id="r3" style="display:flex;justify-content:space-between;align-items:center;padding:28px 26px;border-top:1px solid #1C1C1C;border-bottom:1px solid #1C1C1C;font-size:26px;font-weight:600"><span>Upload at highest quality</span><span id="tg" style="position:relative;width:86px;height:50px;border-radius:999px;background:#3A3A3A;flex:none"><span id="kn" style="position:absolute;top:5px;left:5px;width:40px;height:40px;border-radius:50%;background:#fff"></span></span></div>
 <div style="padding:18px 26px;font-size:19px;line-height:1.45;color:${GR}">Always upload the highest quality photos and videos, even if uploading takes longer.</div></div>`;
 R.innerHTML=chrome()+`<div class="abs" style="left:80px;right:80px;top:330px;height:200px">${['Profile, then the menu','Settings and privacy','Media quality','Upload at highest quality: ON'].map((s,i)=>`<div id="st${i}" class="abs" style="left:0;right:0;top:0;opacity:0;display:flex;align-items:center;gap:26px"><span class="disp" style="flex:none;width:110px;height:110px;border-radius:50%;background:${OR};color:${BK};display:flex;align-items:center;justify-content:center;font-size:66px;line-height:1">${i+1}</span><span class="disp" style="font-size:${i==3?64:76}px;line-height:1">${s}</span></div>`).join('')}</div>`
  +phoneShell(prof+menu+sett+mq+tapDot('tap'),560)},
 f(t){const p=eo(seg(t,0,.6));$('ph').style.transform=`translateY(${(1-p)*300}px)`;$('ph').style.opacity=p;
  const T=[0,2.1,4.1,6.1];const k=T.filter(x=>t>=x).length-1;
  for(let i=0;i<4;i++){const e=$('st'+i);const q=i===k?eo(seg(t,T[i],T[i]+.35)):0;e.style.opacity=q;e.style.transform=`translateY(${(1-q)*30}px)`}
  for(let i=1;i<4;i++){const e=$('s'+i);const q=eo(seg(t,T[i]-.25,T[i]+.15));e.style.transform=`translateX(${(1-q)*100}%)`}
  const taps=[[440,108,1.2],[200,124,3.2],[200,520,5.2],[420,108,7.0]];const tp=$('tap');tp.style.opacity=0;
  for(const [x,y,s] of taps){if(t>=s-.4&&t<s+.6){tp.style.left=(x-35)+'px';tp.style.top=(y-35)+'px';tp.style.opacity=t<s?seg(t,s-.4,s):1-seg(t,s,s+.6);tp.style.transform=`scale(${1+.4*seg(t,s,s+.6)})`}}
  if($('r1'))$('r1').style.background=t>3.0&&t<4.2?'rgba(255,90,31,.18)':'transparent';
  if($('r2'))$('r2').style.background=t>5.0&&t<6.2?'rgba(255,90,31,.18)':'transparent';
  const on=seg(t,7.0,7.3);$('tg').style.background=on>.5?OR:'#3A3A3A';$('kn').style.left=(5+36*eo(on))+'px';}};
// ---------- VIDEO 3: hooks ----------
function hookScene(n,parts,example){return {d:4.6,build(){
 const tpl=parts.map(p=>p.b?`<span class="blank" style="display:inline-block;background:${OR};color:${BK};padding:0 14px;border-radius:10px;margin:4px 0;opacity:0;transform:scale(.6)">${p.t}</span>`:`<span>${p.t}</span>`).join(' ');
 R.innerHTML=chrome()+`<div id="blk" class="abs" style="left:80px;right:80px;top:400px;display:flex;flex-direction:column">
 <div id="lab" style="display:flex;align-items:center;gap:20px;opacity:0;margin-bottom:34px"><span class="disp" style="font-size:90px;color:transparent;-webkit-text-stroke:2px ${OR};line-height:1">0${n}</span><span class="mono" style="font-size:26px;color:${OR}">Hook template</span></div>
 <div id="card" style="border:2px solid rgba(244,242,238,.14);border-radius:36px;padding:50px 46px;background:#121212;opacity:0"><div class="disp" style="font-size:84px;line-height:1.14">${tpl}</div></div>
 <div id="ex" style="margin-top:50px;opacity:0"><div class="mono" style="font-size:22px;color:${GR};margin-bottom:16px">Example</div><div style="font-size:46px;line-height:1.35;font-weight:600">“${example}”</div></div></div>`;centerBlk();},
 f(t){fadeIn('lab',t,0,.4,10);fadeIn('card',t,.1,.6,40);document.querySelectorAll('.blank').forEach((b,i)=>{const q=seg(t,.9+i*.35,1.25+i*.35);b.style.opacity=q;b.style.transform=`scale(${.6+.4*back(q)})`});fadeIn('ex',t,2.1,2.6)}}}
window.VIDEOS={
 ai:{series:"Instagram update",scenes:[
  titleScene({kicker:"New this week",lines:["Instagram just","changed the rules","on AI posts."],hl:[2],sub:"Rolling out from 2 December 2026."}),
  pointScene({num:"01",label:"What changed",lines:["Realistic AI posts","with no label","won't be shown","to new people."],hl:[2,3],body:"They stop being recommended, so only your followers can find them."}),
  pointScene({num:"02",label:"The risk",lines:["Keep doing it","and your whole","profile loses reach."],hl:[2],body:"Instagram says repeat offenders can have their entire profile excluded from recommendations."}),
  pointScene({num:"03",label:"The good news",lines:["Labelled AI","is not","penalised."],hl:[2],body:"Use AI all you want. Just be honest about it.",d:3.6}),
  AI_TOGGLE,
  endScene({lines:["Follow for every","Instagram update."],hl:[1],cta:"Send this to your social media manager",small:"New update every Friday"})]},
 quality:{series:"Turn this on",scenes:[
  titleScene({kicker:"Hidden setting",lines:["Your reels look","blurry because","of this setting."],hl:[2],sub:"It's switched off by default on most accounts."}),
  pointScene({num:"!",label:"Why it happens",lines:["Instagram shrinks","your upload","to save data."],hl:[2],body:"One switch tells it to always upload at full quality.",d:3.6}),
  STEPS,
  pointScene({num:"+",label:"Bonus",lines:["Also turn off","data saver."],hl:[1],body:"It lowers your quality on purpose. Settings and privacy, then Media quality or Data usage.",d:4.2}),
  endScene({lines:["Save this.","Turn it on now."],hl:[1],cta:"Send it to someone with blurry reels",small:"Menu names can vary by app version"})]},
 hooks:{series:"Steal this hook",scenes:[
  titleScene({kicker:"Copy and paste",lines:["3 hooks that","stop the","scroll."],hl:[2],sub:"Fill in the orange blanks. Save this for your next video."}),
  hookScene(1,[{t:"If you're a"},{t:"founder",b:1},{t:"in"},{t:"Dubai,",b:1},{t:"stop"},{t:"doing this.",b:1}],"If you're a coach in Dubai, stop posting quotes."),
  hookScene(2,[{t:"I"},{t:"doubled sales",b:1},{t:"in"},{t:"6 weeks.",b:1},{t:"Here's what I changed."}],"I booked 4 new clients in 30 days. Here's what I changed."),
  hookScene(3,[{t:"Nobody tells you"},{t:"this",b:1},{t:"about"},{t:"your industry.",b:1}],"Nobody tells you this about opening a cafe in Dubai."),
  endScene({lines:["Save it.","Use it today."],hl:[1],cta:"Send this to a founder who needs better hooks",small:"New hook every week · @hopestudio.uae"})]},
};

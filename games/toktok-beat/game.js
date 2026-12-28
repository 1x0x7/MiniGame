'use strict';
{
/* ========== 바꾸기 쉬운 설정 ========== */
const CFG={
  bpm:120,
  judge:[ // 순서대로 검사. weight 는 10점 만점
    {id:'perfect',name:'Perfect',ms:45,weight:10,color:'#0f7f64'},
    {id:'great',name:'Great',ms:85,weight:7,color:'#2f5be0'},
    {id:'good',name:'Good',ms:120,weight:4,color:'#a85a00'}],
  miss:{id:'miss',name:'Miss',color:'#c23a2e'},
  grades:[['S',950000],['A',850000],['B',700000],['C',0]],
  lanes:[ // code 는 실제 키 위치라서 한글 입력 상태에서도 동작
    {key:'D',code:'KeyD',color:'#FF6B5E',dark:'#dd4539',shape:'circle'},
    {key:'F',code:'KeyF',color:'#FFC145',dark:'#e39c14',shape:'square'},
    {key:'J',code:'KeyJ',color:'#2FBF9B',dark:'#1b9677',shape:'triangle'},
    {key:'K',code:'KeyK',color:'#4D7CFE',dark:'#2f58d2',shape:'diamond'}],
  levels:{easy:{name:'쉬움',fall:1.5},normal:{name:'보통',fall:1.2}},
  hitVolume:.35,countdown:3,syncMax:200};

/* ========== 악보: 한 줄이 한 마디, 한 글자가 8분음표 ==========
   mel  0=도 1=레 ... 7=높은 도, a=높은 파, b=높은 솔
   easy/normal  1~4=레인, a=1+4, b=2+3, c=1+3, d=2+4 (동시치기)   */
const PARTS={
intro:{ch:'CG',lv:0,mel:['0.2.4.2.','4...6.8.'],easy:['........','2...3...'],normal:['........','2...3.4.']},
verse:{ch:'CGAFCGAF',lv:1,
  mel:['4.4.5.42','1.1.4.21','5.5.7.54','3.5.4.34','4.4.5.42','1.4.6.87','7.5.4.54','3.3.5.67'],
  easy:['2...3.2.','1...2.3.','3...4.3.','4...2.1.','2...3.2.','1...2.3.','4...3.2.','1...3.4.'],
  normal:['2.2.3.21','1.1.3.21','3.3.4.32','1.3.2.12','2.2.3.21','1.2.3.43','4.3.2.32','1.1.2.34']},
chorus:{ch:'CGAFCGAF',lv:2,
  mel:['9.9879.7','8.8678.6','7.7567.5','5.7.8.79','9.9879.b','b.8.6.86','9.8.7.56','7.789.7.'],
  easy:['1.2.3.4.','4.3.2...','1.2.3.4.','3.2.1...','2.3.4.3.','2.1.2...','3.2.3.4.','4.2.1...'],
  normal:['a.4324.2','b.3213.1','a.2132.4','1.2.3.b4','c.4324.4','d.3.2.31','a.3.2.12','b.234.b.']},
rest:{ch:'CGAF',lv:0,mel:['9...7.8.','8...6.7.','7...5.6.','5.7.8.9.'],
  easy:['4...2...','3...1...','4...2...','1...3...'],normal:['4...2.3.','4...1.2.','3...1.2.','1.2.3.4.']}};
PARTS.last={...PARTS.chorus,ch:'CGAFCGAE',mel:[...PARTS.chorus.mel.slice(0,7),'3.5.7...'],
  easy:[...PARTS.chorus.easy.slice(0,7),'1.2.4...'],normal:[...PARTS.chorus.normal.slice(0,7),'1.2.a...']};
const BARS=['intro','verse','chorus','rest','last'].flatMap(k=>PARTS[k].mel.map((m,i)=>({mel:m,easy:PARTS[k].easy[i],normal:PARTS[k].normal[i],ch:PARTS[k].ch[i],lv:PARTS[k].lv})));
const EIGHTH=30/CFG.bpm,LENGTH=BARS.length*8*EIGHTH,BEAT=60/CFG.bpm;
const TWO={a:[0,3],b:[1,2],c:[0,2],d:[1,3]};
const chart=lv=>BARS.flatMap((b,i)=>[...b[lv]].flatMap((c,j)=>c=='.'?[]:(TWO[c]||[c-1]).map(lane=>({t:(i*8+j)*EIGHTH,lane}))));

const $=i=>document.getElementById(i),calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const store={get(k,d){try{return JSON.parse(localStorage.getItem('toktok-beat:'+k))??d}catch{return d}},set(k,v){try{localStorage.setItem('toktok-beat:'+k,JSON.stringify(v))}catch{}}};

/* ========== 소리 ========== */
let ac,master,noise,volume=store.get('volume',80),live=new Set();
function audio(){if(!ac){ac=new(window.AudioContext||window.webkitAudioContext)({latencyHint:'interactive'});
  master=ac.createGain();const c=ac.createDynamicsCompressor();master.connect(c).connect(ac.destination);master.gain.value=(volume/100)**1.6;
  noise=ac.createBuffer(1,ac.sampleRate*.3|0,ac.sampleRate);const d=noise.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1}
  ac.resume()}
const hz=m=>440*2**((m-69)/12),SCALE=[0,2,4,5,7,9,11],note=d=>60+SCALE[d%7]+12*(d/7|0);
const CHORD={C:[48,60,64,67],G:[43,59,62,67],A:[45,57,60,64],F:[41,57,60,65],E:[41,57,60,65]};
function tone(t,f,dur,vol,type,f2,keep){const o=ac.createOscillator(),g=ac.createGain();o.type=type;o.frequency.setValueAtTime(f,t);if(f2)o.frequency.exponentialRampToValueAtTime(f2,t+dur*.6);
  g.gain.setValueAtTime(vol,t);if(keep)g.gain.setValueAtTime(vol*.7,t+dur*.6);g.gain.exponentialRampToValueAtTime(.0005,t+dur);
  o.connect(g).connect(master);o.start(t);o.stop(t+dur+.01);live.add(o);o.onended=()=>live.delete(o)}
function hiss(t,dur,vol,type,freq){const n=ac.createBufferSource(),f=ac.createBiquadFilter(),g=ac.createGain();n.buffer=noise;f.type=type;f.frequency.value=freq;g.gain.setValueAtTime(vol,t);g.gain.exponentialRampToValueAtTime(.0005,t+dur);
  n.connect(f).connect(g).connect(master);n.start(t);n.stop(t+dur);live.add(n);n.onended=()=>live.delete(n)}
function playStep(n,t){const b=BARS[n>>3],i=n&7,m=b.mel[i],end=n>>3==BARS.length-1;let c=CHORD[b.ch];if(end&&i>3)c=CHORD.C;
  if(m!='.'){const f=hz(note(parseInt(m,16))),long=b.mel[i+1]=='.';tone(t,f,end&&i==4?1:long?.34:.2,.13,'square',0,1);if(b.lv==2)tone(t,f/2,.2,.05,'square')}
  if(!end||i<5){tone(t,hz(c[0]-(i%2?0:12)),.2,.34,'triangle',0,1);
    if(b.lv)for(let k=0;k<2;k++)tone(t+k*EIGHTH/2,hz(c[1+(i*2+k)%3]+12),.09,b.lv==2?.045:.03,'square')}
  if(end&&i>4)return;
  if(i==0||i==4||b.lv==2&&i==3)tone(t,150,.16,.55,'sine',45);
  if(i==2||i==6){hiss(t,.12,b.lv?.24:.12,'highpass',1500);tone(t,220,.07,.12,'triangle',120)}
  if(b.lv||i%2==0)hiss(t,.035,i%2?.1:.05,'highpass',7000)}
function pop(lane,hit){const t=ac.currentTime,v=CFG.hitVolume*(hit?1:.35);tone(t,420+lane*70,.07,v,'sine',900+lane*90)}

/* ========== 게임 ========== */
let mode='menu',level=store.get('level','normal'),best=store.get('best',{}),offset=store.get('sync',0);
if(!CFG.levels[level])level='normal';
let notes=[],t0=0,next=0,timer,anchor=null,counting=0,st,parts=[],word=null,press=[9,9,9,9],last=performance.now();
const fresh=()=>({perfect:0,great:0,good:0,miss:0,combo:0,max:0,sum:0,late:0});st=fresh();
// 노트 위치와 판정은 모두 이 시계(오디오 기준)를 쓴다. 화면 시계는 사이를 부드럽게 잇는 데만 쓴다.
function clock(ts){const lat=ac.outputLatency||ac.baseLatency||0,raw=ac.currentTime-t0-lat-offset/1000,p=performance.now();
  if(ac.state!='running'){anchor=null;return raw}
  let s=raw;if(anchor){const e=anchor.s+(p-anchor.p)/1000;if(Math.abs(raw-e)<.06)s=e+(raw-e)*.05}
  anchor={s,p};return s+(ts?Math.min(0,(ts-p)/1000):0)}
const score=()=>notes.length?Math.round(1e6*st.sum/(10*notes.length)):0;
function silence(){clearInterval(timer);for(const o of live)try{o.stop()}catch{}live.clear()}
function show(m){mode=m;for(const k of['menu','result'])$(k).hidden=m!=k;$('hud').hidden=m!='play';$('pause').hidden=true;$('stage').classList.toggle('play',m=='play');layout()}
function start(){audio();silence();notes=chart(level);st=fresh();parts=[];word=null;anchor=null;next=0;counting=0;press.fill(9);
  t0=ac.currentTime+CFG.countdown+.05;for(let i=0;i<CFG.countdown;i++)tone(t0-CFG.countdown+i,660,.1,.12,'square');
  timer=setInterval(pump,25);$('score').textContent='0';$('fill').style.transform='scaleX(0)';show('play');document.activeElement?.blur()}
function pump(){if(ac.state!='running')return;while(next<BARS.length*8&&t0+next*EIGHTH<ac.currentTime+.2){playStep(next,Math.max(ac.currentTime,t0+next*EIGHTH));next++}}
function settle(n,j,d){n.done=1;st[j.id]++;word={j,t:0};
  if(j==CFG.miss)st.combo=0;
  else{st.combo++;st.max=Math.max(st.max,st.combo);st.sum+=j.weight;st.late+=d;
    if(!calm)for(let i=0;i<9;i++){const a=i/9*6.28+Math.random()*.4,v=150+Math.random()*170;parts.push({lane:n.lane,x:laneX(n.lane),y:LY,vx:Math.cos(a)*v,vy:Math.sin(a)*v-90,r:4+Math.random()*5,l:0})}}
  $('score').textContent=score().toLocaleString('ko')}
function hit(lane,ts){if(mode!='play'||!$('pause').hidden||counting)return;
  const t=clock(ts),n=notes.find(n=>!n.done&&n.lane==lane&&Math.abs(t-n.t)*1000<=CFG.judge.at(-1).ms);press[lane]=0;pop(lane,n);
  if(n){const d=(t-n.t)*1000;settle(n,CFG.judge.find(j=>Math.abs(d)<=j.ms),d)}}
function pause(){if(mode!='play'||!$('pause').hidden)return;counting=0;ac.suspend();$('pause').hidden=false;$('resume').focus({focusVisible:false})}
function resume(){$('pause').hidden=true;const me=resume.id=setInterval(()=>{if(me!=resume.id||mode!='play'||!$('pause').hidden||!counting)return clearInterval(me);
  if(!--counting){clearInterval(me);anchor=null;ac.resume()}},1000);counting=3;document.activeElement?.blur()}
function finish(){silence();const v=score(),old=best[level]||0,hits=st.perfect+st.great+st.good,avg=hits?Math.round(st.late/hits/10)*10:0;
  if(v>old){best[level]=v;store.set('best',best)}
  $('grade').textContent=CFG.grades.find(g=>v>=g[1])[0];$('total').textContent=v.toLocaleString('ko')+'점';
  $('note').textContent=[CFG.levels[level].name,!st.miss&&'풀콤보!',v>old&&'최고 기록!'].filter(Boolean).join('  ·  ');
  $('stats').innerHTML=[['최대 콤보',st.max],...[...CFG.judge,CFG.miss].map(j=>[j.name,st[j.id]])].map(([k,n])=>`<div><dt>${k}</dt><dd>${n}</dd></div>`).join('');
  const far=hits>9&&Math.abs(avg)>=20;$('tip').hidden=$('fix').hidden=!far;$('tip').textContent=`평균 ${Math.abs(avg)}ms ${avg>0?'늦게':'빨리'} 쳤어요. 기기 소리가 밀리는 것일 수 있어요.`;
  $('fix').onclick=()=>{setSync(offset+avg);$('fix').hidden=true;$('tip').textContent='다음 판부터 반영돼요.'};
  show('result');$('again').focus({focusVisible:false})}
/* ========== 주소 처리: ''(시작 화면)과 'play' ==========
   사이트(iframe) 안에서만 주소를 바꾼다. 단독으로 열면 화면만 바뀐다. */
const SITE=(()=>{try{return parent!==self&&parent.location.origin===location.origin}catch{return false}})();
function go(path){if(!SITE)return;location.replace('#/'+path);parent.postMessage({type:'navigate',path},location.origin)}
function route(){const play=location.hash=='#/play';
  if(!play&&mode!='menu')menu();
  else if(play&&mode=='menu'&&ac)start()} // 소리는 첫 클릭 뒤에만 켤 수 있어 새로 열었을 때는 시작 화면을 보여 준다
addEventListener('hashchange',route);
const play=()=>{start();go('play')},home=()=>{menu();go('')};
function menu(){silence();ac?.resume();counting=0;levels();show('menu')}
function levels(){$('levels').innerHTML=Object.entries(CFG.levels).map(([k,l])=>`<div><input type="radio" name="lv" id="lv-${k}" value="${k}"${k==level?' checked':''}><label for="lv-${k}">${l.name}<small>${best[k]?`최고 ${(+best[k]).toLocaleString('ko')}`:`노트 ${chart(k).length}개`}</small></label></div>`).join('')}
$('levels').onchange=e=>{level=e.target.value;store.set('level',level)};
function setSync(v){offset=Math.max(-CFG.syncMax,Math.min(CFG.syncMax,v));store.set('sync',offset);$('off').textContent=(offset>0?'+':'')+offset+'ms'}

/* ========== 그림 ========== */
const cv=$('cv'),g=cv.getContext('2d'),INK='#2B2440';let W,H,DPR,BX,BW,LW,LY,R,cast;
const laneX=i=>BX+LW*(i+.5);
function layout(){const r=$('stage').getBoundingClientRect();W=r.width;H=r.height;DPR=Math.min(2,devicePixelRatio||1);if(!W||!H)return;
  cv.width=W*DPR;cv.height=H*DPR;BW=Math.min(W,460);BX=(W-BW)/2;LW=BW/4;R=Math.min(LW*.33,H*.05,36);LY=H-Math.max(76,Math.min(150,H*.2));
  const c=mode!='play'&&$(mode).querySelector('.cast').getBoundingClientRect();cast=c&&{x:c.left-r.left,y:c.top-r.top,w:c.width,h:c.height}}
function path(s,r){g.beginPath();
  if(s=='circle')return g.arc(0,0,r,0,7);
  if(s=='square')return g.roundRect(-r*.92,-r*.92,r*1.84,r*1.84,r*.38);
  const p=s=='triangle'?[[0,-r*1.2],[r*1.22,r*.95],[-r*1.22,r*.95]]:[[0,-r*1.25],[r*1.25,0],[0,r*1.25],[-r*1.25,0]],q=p.length;
  g.moveTo((p[q-1][0]+p[0][0])/2,(p[q-1][1]+p[0][1])/2);for(let i=0;i<q;i++){const a=p[i],b=p[(i+1)%q];g.arcTo(a[0],a[1],b[0],b[1],r*.32)}g.closePath()}
function dot(x,y,a,b,f){g.fillStyle=f;g.beginPath();g.ellipse(x,y,a,b,0,0,7);g.fill()}
function jelly(i,x,y,r,o={}){const L=CFG.lanes[i];g.save();g.translate(x,y);if(o.rot)g.rotate(o.rot);const k=o.squash||0;g.translate(0,k*r*.5);g.scale(1+k*.35,1-k*.4);
  path(L.shape,r);g.fillStyle=L.dark;g.fill();g.save();g.clip();g.translate(0,-r*.2);path(L.shape,r*1.02);g.fillStyle=L.color;g.fill();g.restore();
  path(L.shape,r);g.lineWidth=Math.max(2.5,r*.09);g.strokeStyle=INK;g.stroke();
  const hx=L.shape=='triangle'?-.2:-.42,hy=L.shape=='triangle'?-.42:L.shape=='diamond'?-.45:-.55;g.save();g.translate(hx*r,hy*r);g.rotate(-.6);dot(0,0,r*.2,r*.1,'#ffffffd9');g.restore();
  if(o.face){const f=L.shape=='triangle'?.28:.05;g.lineWidth=r*.075;g.lineCap='round';
    for(const s of[-1,1]){if(k>.25||o.blink){g.beginPath();g.arc(s*r*.32,r*(f+.04),r*.11,Math.PI*1.1,Math.PI*1.9);g.stroke()}else{dot(s*r*.32,r*f,r*.095,r*.125,INK);dot(s*r*.32+r*.03,r*(f-.05),r*.035,r*.04,'#fff')}
      dot(s*r*.54,r*(f+.2),r*.1,r*.06,'#ffffff80')}
    g.beginPath();if(k>.25){g.fillStyle=INK;g.arc(0,r*(f+.16),r*.13,0,Math.PI);g.fill()}else{g.arc(0,r*(f+.1),r*.12,.25,Math.PI-.25);g.stroke()}}
  g.restore()}
const DECOR=[[0,.0,.86,.3],[1,1,.1,.24],[2,.97,.8,.27],[3,.05,.16,.17],[1,.2,.52,.07],[0,.82,.46,.08]];
function backdrop(b){g.fillStyle='#FFF6E5';g.fillRect(0,0,W,H);const m=Math.min(W,H),TINT=['#ffd3c4','#ffe6ae','#c3ecd9','#ccd9fb'];
  for(const[i,x,y,r]of DECOR){g.save();g.translate(W*x,H*y);g.rotate(i*.35+x-.3);const k=1+b*.025;g.scale(k,k);path(CFG.lanes[i].shape,m*r);g.fillStyle=TINT[i];g.fill();g.restore()}}
function castRow(t){if(!cast)return;const r=Math.min(cast.w/11,cast.h*.27,64),y=cast.y+cast.h/2+r*.45;
  for(let i=0;i<4;i++){const p=((t/BEAT/2-i/4)%1+1)%1,h=calm?0:Math.max(0,Math.sin(p*4*Math.PI)*(p<.25)),land=calm?0:p>=.25&&p<.36?Math.sin((p-.25)/.11*Math.PI)*.45:0,x=W/2+(i-1.5)*r*2.7;
    dot(x,y+r*1.22,r*(1-h*.3),r*.13,'#2b244026');jelly(i,x,y-h*r*.85,r,{face:1,squash:land,blink:(t+i*.9)%3.6<.12})}}
function board(t){const fall=CFG.levels[level].fall;
  g.fillStyle='#fffdf8';g.fillRect(BX,0,BW,H);
  for(let i=0;i<4;i++){const p=press[i];if(p<.16){g.globalAlpha=(1-p/.16)*.4;g.fillStyle=CFG.lanes[i].color;g.fillRect(BX+LW*i,0,LW,H);g.globalAlpha=1}}
  g.fillStyle='#2b24401f';for(let i=1;i<4;i++)g.fillRect(BX+LW*i-1,0,2,H);
  g.fillStyle=INK;if(W>BW){g.fillRect(BX-3,0,3,H);g.fillRect(BX+BW,0,3,H)}
  // 콤보와 판정은 노트 뒤에
  g.textAlign='center';const f=n=>g.font=n+'px Jua,"Malgun Gothic",sans-serif',mid=H*.4;
  if(st.combo>1){g.fillStyle=INK;f(64+(word&&!calm?Math.max(0,1-word.t/.12)*10:0));g.fillText(st.combo,W/2,mid);f(18);g.fillText('콤보',W/2,mid+24)}
  // 판정선과 받침
  g.fillStyle=INK;g.fillRect(BX,LY-3,BW,6);
  for(let i=0;i<4;i++){g.save();g.translate(laneX(i),LY);path(CFG.lanes[i].shape,R*1.12);g.fillStyle='#fffdf8';g.fill();g.lineWidth=4;g.strokeStyle=CFG.lanes[i].dark;g.stroke();g.restore()}
  const HUD=74,y0=HUD-R;
  for(let k=notes.length-1;k>=0;k--){const n=notes[k],d=n.t-t;if(d>fall||d<-.4||n.done&&d>-.12)continue;
    if(n.done&&!n.gone)continue;g.globalAlpha=d<-.12?Math.max(0,1+(d+.12)*4):1;jelly(n.lane,laneX(n.lane),LY-(LY-y0)*d/fall,R);g.globalAlpha=1}
  g.fillStyle='#fffdf8';g.fillRect(BX,0,BW,HUD);
  // 아래 캐릭터
  const ph=H-LY,cr=Math.min(LW*.25,ph*.2,27),small=ph<90,cy=small?H-cr*1.3:LY+ph*.56;
  for(let i=0;i<4;i++){const q=press[i]<.18?Math.sin(press[i]/.18*Math.PI)*.8:0;jelly(i,laneX(i),cy,cr,{face:1,squash:q});g.fillStyle=INK;f(18);g.fillText(CFG.lanes[i].key,laneX(i)+(small?cr*2.1:0),H-Math.max(6,ph*.06))}
  for(const p of parts){g.globalAlpha=Math.max(0,1-p.l/.4);g.save();g.translate(p.x,p.y);path(CFG.lanes[p.lane].shape,p.r);g.fillStyle=CFG.lanes[p.lane].color;g.fill();g.restore()}g.globalAlpha=1;
  if(word&&word.t<.5&&!counting){f(34);g.lineWidth=7;g.lineJoin='round';g.strokeStyle='#fffdf8';g.fillStyle=word.j.color;g.strokeText(word.j.name,W/2,mid+66);g.fillText(word.j.name,W/2,mid+66)}
  const c=counting||(t<0?Math.min(CFG.countdown,Math.ceil(-t)):0);if(c){f(120);g.lineWidth=14;g.lineJoin='round';g.strokeStyle='#fffdf8';g.fillStyle=INK;g.strokeText(c,W/2,mid+30);g.fillText(c,W/2,mid+30)}}
function frame(){requestAnimationFrame(frame);const now=performance.now(),dt=Math.min(.05,(now-last)/1000);last=now;if(!W||!H)return;
  const play=mode=='play',held=!$('pause').hidden||counting;let t=play?clock():now/1000;
  if(play&&!held){const late=CFG.judge.at(-1).ms/1000;for(const n of notes)if(!n.done&&t>n.t+late){n.gone=1;settle(n,CFG.miss)}
    $('fill').style.transform=`scaleX(${Math.max(0,Math.min(1,t/LENGTH))})`;if(t>LENGTH+.6){finish();t=now/1000}}
  if(!held){for(let i=0;i<4;i++)press[i]+=dt;if(word)word.t+=dt;for(const p of parts){p.l+=dt;p.vy+=700*dt;p.x+=p.vx*dt;p.y+=p.vy*dt}parts=parts.filter(p=>p.l<.4)}
  g.setTransform(DPR,0,0,DPR,0,0);const b=((t/BEAT)%1+1)%1;backdrop(calm?0:(1-b)**2);if(mode=='play')board(t);else castRow(t)}

/* ========== 입력 ========== */
addEventListener('keydown',e=>{if(e.ctrlKey||e.metaKey||e.altKey||mode!='play')return;
  if(e.code=='Escape'){e.preventDefault();$('pause').hidden?pause():resume();return}
  const i=CFG.lanes.findIndex(l=>l.code==e.code);if(i>=0){e.preventDefault();if(!e.repeat)hit(i,e.timeStamp)}});
$('stage').addEventListener('pointerdown',e=>{if(mode!='play'||e.target.closest('button,#pause'))return;e.preventDefault();hit(Math.max(0,Math.min(3,Math.floor((e.clientX-BX)/LW))),e.timeStamp)});
$('stage').addEventListener('contextmenu',e=>mode=='play'&&e.preventDefault());
$('start').onclick=$('again').onclick=$('retry').onclick=play;$('home').onclick=$('quit').onclick=home;$('stop').onclick=pause;$('resume').onclick=resume;
$('minus').onclick=()=>setSync(offset-10);$('plus').onclick=()=>setSync(offset+10);
$('vol').value=volume;$('vol').oninput=e=>{volume=+e.target.value;store.set('volume',volume);if(ac)master.gain.value=(volume/100)**1.6};
addEventListener('blur',pause);document.addEventListener('visibilitychange',()=>document.hidden&&pause());
setSync(offset);menu();const ro=new ResizeObserver(layout);ro.observe($('stage'));for(const c of document.querySelectorAll('.cast'))ro.observe(c);
requestAnimationFrame(frame);
}

'use strict';
{
const $=i=>document.getElementById(i),calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const store={get(k,d){try{return JSON.parse(localStorage.getItem('moon-rabbit:'+k))??d}catch{return d}},set(k,v){try{localStorage.setItem('moon-rabbit:'+k,JSON.stringify(v))}catch{}}};

/* ---------- 곡 데이터: 한 글자 = 16분음표. mel 은 5음계 음, hit 은 L/R/B(양쪽) ---------- */
const SONGS=[
{id:'cho',name:'초승달',level:'쉬움',bpm:92,lead:1.7,key:60,order:'ABABCDCDABCDCDAB',bars:{
A:['4...5...7...5...','L...R...L...R...'],B:['4...2...0.......','L...R...B.......'],
C:['2.4.5...7.5.4...','L.L.R...R.R.L...'],D:['5...4.2.0.......','L...R.R.B.......']}},
{id:'ban',name:'반달',level:'보통',bpm:118,lead:1.45,key:62,order:'ABADCBCDEEABCDCDEEABADCD',bars:{
A:['5.7.9..75.4.5...','L.R.L...R.L.R...'],B:['4.5.7..54.2.4...','R.L.R...L.R.L...'],
C:['7..7..9.7.5.4.2.','L..L..R.L.R.L.R.'],D:['0...2.4.5.4.2...','B...L.R.L.R.B...'],
E:['9...7...5.7.4...','B...B...L.R.L...']}},
{id:'bo',name:'보름달',level:'어려움',bpm:144,lead:1.2,key:64,order:'ABADABCDEEFFABCFABADEECFCFABCDEF',bars:{
A:['5.57.5.79.7.5.4.','L.LR.L.RL.R.L.R.'],B:['4.45.4.57.5.4.2.','R.RL.R.LR.L.R.L.'],
C:['7.9.7.9.7975542.','L.L.R.R.LRLRL.B.'],D:['0..2..4.5..7..9.','B..L..R.L..R..B.'],
E:['9...7...5...7.9.','B...B...B...L.R.'],F:['9.7.9.7.54542.0.','L.R.L.R.LRLRL.B.']}}];
const PENTA=[0,2,4,7,9],ROOT=[0,9,5,7],PERFECT=.05,GOOD=.11;
const step=s=>60/s.bpm/4,len=s=>s.order.length*16*step(s);
function chart(s){const out=[];[...s.order].forEach((c,b)=>[...s.bars[c][1]].forEach((h,i)=>{
  if(h=='.')return;const t=(b*16+i)*step(s),two=h=='B';
  if(h!='R')out.push({t,side:0,two});if(h!='L')out.push({t,side:1,two})}));return out}

/* ---------- 소리 ---------- */
let ac,bus,noise;
function audio(){if(!ac){ac=new(window.AudioContext||window.webkitAudioContext)({latencyHint:'interactive'});
  const c=ac.createDynamicsCompressor();c.connect(ac.destination);bus=c;
  noise=ac.createBuffer(1,ac.sampleRate*.3,ac.sampleRate);const d=noise.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1}
  ac.resume()}
const hz=m=>440*2**((m-69)/12);
let live=new Set();
function tone(t,f,dur,vol,type,f2){const o=ac.createOscillator(),g=ac.createGain();o.type=type;o.frequency.setValueAtTime(f,t);
  if(f2)o.frequency.exponentialRampToValueAtTime(f2,t+dur*.5);
  g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(vol,t+.004);g.gain.exponentialRampToValueAtTime(.0008,t+dur);
  o.connect(g).connect(bus);o.start(t);o.stop(t+dur+.02);live.add(o);o.onended=()=>live.delete(o)}
function hiss(t,dur,vol,freq){const n=ac.createBufferSource(),f=ac.createBiquadFilter(),g=ac.createGain();n.buffer=noise;f.type='bandpass';f.frequency.value=freq;
  g.gain.setValueAtTime(vol,t);g.gain.exponentialRampToValueAtTime(.0008,t+dur);n.connect(f).connect(g).connect(bus);n.start(t);n.stop(t+dur);live.add(n);n.onended=()=>live.delete(n)}
const pluck=(t,m,v)=>{tone(t,hz(m)*1.012,.55,v,'triangle',hz(m));tone(t,hz(m+12),.22,v*.3,'sine')};
function playStep(s,n,t){const b=n>>4,i=n&15,p=s.bars[s.order[b]],r=ROOT[b%4],m=p[0][i],last=b==s.order.length-1;
  if(m!='.'){const d=+m;pluck(t,s.key+PENTA[d%5]+12*(d/5|0),.26)}
  const root=s.key-24+(r>5?r-12:r)+12;
  if(i%8==0||i==6&&s.bpm>100||i==14&&s.bpm>130)tone(t,hz(root),.34,.3,'triangle');
  if(i==4||i==12){for(const k of[12,r==9?15:16,19])tone(t,hz(root+k),.3,.045,'sawtooth')}
  if(i==0||i==10||i==8&&s.bpm>130)tone(t,130,.28,.5,'sine',48);
  if(i==4||i==12||last&&i>11)hiss(t,.11,.3,1900);
  if(i%4==2||s.bpm>130&&i%2==0)hiss(t,.035,.12,7500)}
function thump(side,q){const t=ac.currentTime;tone(t,side?210:165,.16,q?.42:.2,'sine',70);hiss(t,.05,q?.3:.12,side?1300:900)}

/* ---------- 게임 상태 ---------- */
let mode='menu',song=SONGS[0],notes=[],t0=0,next=0,timer,anchor=null,offset=store.get('offset',0),best=store.get('best',{});
if(!Number.isFinite(offset))offset=0;
let st,parts=[],word=null,arm=[9,9],sad=[9,9],squash=9,now=performance.now(),last=now;
const fresh=()=>({p:0,g:0,m:0,combo:0,max:0,sum:0,n:0});st=fresh();
function clock(ts=performance.now()){ // 오디오 시계를 화면 시계로 부드럽게 이어 준다
  const lat=ac.outputLatency||ac.baseLatency||0,raw=ac.currentTime-t0-lat-offset/1000,p=performance.now();
  if(ac.state!='running'){anchor=null;return raw}
  if(!anchor||Math.abs(raw-(anchor.s+(p-anchor.p)/1000))>.06)anchor={s:raw,p};
  else{const e=anchor.s+(p-anchor.p)/1000;anchor={s:e+(raw-e)*.05,p}}
  return anchor.s+Math.min(0,(ts-p)/1000)}
const score=()=>notes.length?Math.round(90000*(st.p+st.g*.6)/notes.length+10000*st.max/notes.length):0;
function silence(){clearInterval(timer);for(const o of live)try{o.stop()}catch{}live.clear()}
function show(m){mode=m;$('menu').hidden=m!='menu';$('result').hidden=m!='result';$('panel').hidden=m=='play';$('top').hidden=m=='play';
  $('hud').hidden=$('pads').hidden=m!='play';$('pause').hidden=true;$('stage').classList.toggle('play',m=='play');layout()}
function start(s){audio();silence();song=s;notes=chart(s);st=fresh();parts=[];word=null;anchor=null;next=0;counting=0;
  const beat=60/s.bpm;t0=ac.currentTime+beat*4+.25;for(let i=0;i<4;i++)tone(t0-beat*(4-i),i==3?1320:880,.09,.25,'triangle');
  timer=setInterval(pump,25);$('score').textContent='0';show('play');document.activeElement?.blur()}
function pump(){if(ac.state!='running')return;const total=song.order.length*16;
  while(next<total&&t0+next*step(song)<ac.currentTime+.18){playStep(song,next,Math.max(ac.currentTime,t0+next*step(song)));next++}}
function judge(n,q,d){n.done=q;st.n++;
  if(q=='m'){st.m++;st.combo=0;sad[n.side]=0;word={s:'놓침',c:'#a3341d',t:0}}
  else{st[q]++;st.combo++;st.max=Math.max(st.max,st.combo);st.sum+=d;
    word=q=='p'?{s:'찰떡!',c:'#0b7f6b',t:0}:{s:d<0?'조금 빨라요':'조금 늦어요',c:'#a85a00',t:0};
    squash=0;if(!calm)for(let i=0;i<(q=='p'?12:5);i++)parts.push({x:0,y:-96,vx:(Math.random()-.5)*340,vy:-90-Math.random()*230,r:2+Math.random()*4,l:0})}
  $('score').textContent=score().toLocaleString('ko')}
function press(side,ts){if(mode!='play'||!$('pause').hidden||counting)return;
  const t=clock(ts),pad=$('pads').children[side];arm[side]=0;pad.classList.add('on');setTimeout(()=>pad.classList.remove('on'),90);
  const n=notes.find(n=>!n.done&&n.side==side&&Math.abs(t-n.t)<=GOOD);thump(side,n);
  if(n){const d=t-n.t;judge(n,Math.abs(d)<=PERFECT?'p':'g',d)}}
let counting=0;
function pause(){if(mode!='play'||!$('pause').hidden)return;counting=0;ac.suspend();$('pause').hidden=false;$('resume').focus()}
function resume(){if(clock()<0)return start(song); // 시작 박자를 세는 중에 멈췄으면 처음부터 다시 센다
  $('pause').hidden=true;counting=3;const id=setInterval(()=>{if(mode!='play'||!$('pause').hidden||!counting)return clearInterval(id);
  if(!--counting){clearInterval(id);anchor=null;ac.resume()}},600);document.activeElement?.blur()}
let pieces=0;
function finish(){silence();const v=score(),old=best[song.id]||0,avg=st.p+st.g?Math.round(st.sum/(st.p+st.g)*1000):0;
  pieces=Math.max(1,Math.round(v/10000));if(v>old){best[song.id]=v;store.set('best',best)}
  $('head').textContent=v.toLocaleString('ko')+'점';
  $('sub').textContent=`${song.name}, 인절미 ${pieces}개 완성`+(v>old&&old?' (최고 기록!)':st.m==0?' (한 번도 안 놓쳤어요!)':'');
  $('stats').innerHTML=[['찰떡',st.p],['아쉬움',st.g],['놓침',st.m],['최대 콤보',st.max]].map(([k,n])=>`<div><dt>${k}</dt><dd>${n}</dd></div>`).join('');
  const far=Math.abs(avg)>=15&&st.p+st.g>9;$('tip').textContent=far?`평균 ${Math.abs(avg)}ms ${avg>0?'늦게':'빨리'} 눌렀어요.`:'박자가 잘 맞았어요.';
  if(st.p+st.g<10)$('tip').textContent='';
  $('fix').hidden=!far;$('fix').onclick=()=>{setOff(offset+avg);$('fix').hidden=true;$('tip').textContent='다음 판부터 적용돼요.'};
  show('result');$('again').focus({focusVisible:false,preventScroll:true})}
/* ---------- 주소 처리: ''(시작 화면)과 'play' ----------
   사이트(iframe) 안에서만 주소를 바꾼다. 단독으로 열면 화면만 바뀐다. */
const SITE=(()=>{try{return parent!==self&&parent.location.origin===location.origin}catch{return false}})();
function go(path){if(!SITE)return;location.replace('#/'+path);parent.postMessage({type:'navigate',path},location.origin)}
function route(){const play=location.hash=='#/play';
  if(!play&&mode!='menu')menu();
  else if(play&&mode=='menu'&&ac)start(song)} // 소리는 첫 클릭 뒤에만 켤 수 있어 새로 열었을 때는 시작 화면을 보여 준다
addEventListener('hashchange',route);
const play=s=>{start(s);go('play')},home=()=>{menu();go('')};
function menu(){silence();ac?.resume();$('head').textContent='달토끼 떡방아';$('sub').textContent='박자에 맞춰 떡을 쳐 주세요';songs();show('menu')}
function songs(){const ph=['M24 4a20 20 0 1 1 0 40a26 26 0 0 0 0-40','M24 4a20 20 0 0 1 0 40z','M24 4a20 20 0 1 1 0 40a20 20 0 1 1 0-40'];
  $('songs').innerHTML=SONGS.map((s,i)=>`<button id="song-${s.id}"><svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="23" fill="#e4572e"/><circle cx="24" cy="24" r="20" fill="#b83a1e"/><path d="${ph[i]}" fill="#fff1cf"/></svg><b>${s.name}</b><span>${s.level}, ${Math.round(len(s))}초${best[s.id]?`<br>최고 ${(+best[s.id]).toLocaleString('ko')}점`:''}</span></button>`).join('');
  SONGS.forEach(s=>$('song-'+s.id).onclick=()=>play(s))}
function setOff(v){offset=Math.max(-300,Math.min(300,v));store.set('offset',offset);$('off').textContent=(offset>0?'+':'')+offset+'ms'}

/* ---------- 그림 ---------- */
const cv=$('cv'),g=cv.getContext('2d'),bg=document.createElement('canvas');let W,H,PH,GY,S,DPR;
function layout(){const r=$('stage').getBoundingClientRect();W=r.width;H=r.height;DPR=Math.min(2,devicePixelRatio||1);
  if(!W||!H)return;
  PH=mode=='play'?(H<480?122:172):$('panel').offsetHeight;GY=H-PH;S=Math.min(W/400,GY/400,1.7);
  for(const c of[cv,bg]){c.width=W*DPR;c.height=H*DPR}paint(bg.getContext('2d'))}
function blob(c,x,y,rx,ry,f,a=0){c.fillStyle=f;c.beginPath();c.ellipse(x,y,rx,ry,a,0,7);c.fill()}
function box(c,x,y,w,h,r,f){c.fillStyle=f;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}
function cloud(c,x,y,k,f){box(c,x-70*k,y,140*k,20*k,10*k,f);box(c,x-40*k,y-16*k,90*k,22*k,11*k,f);box(c,x-100*k,y+16*k,120*k,18*k,9*k,f)}
function hill(c,y,amp,ph,f){c.fillStyle=f;c.beginPath();c.moveTo(0,GY+2);for(let x=0;x<=W+8;x+=8)c.lineTo(x,y-amp*(.5+.5*Math.sin(x/(150*S)+ph))-amp*.3*Math.sin(x/(61*S)+ph*2));c.lineTo(W+8,GY+2);c.fill()}
function pine(c,x,y,k){c.strokeStyle='#5a1a2b';c.lineWidth=9*k;c.lineCap='round';c.beginPath();c.moveTo(x,y);c.bezierCurveTo(x+14*k,y-50*k,x-22*k,y-80*k,x+4*k,y-140*k);c.stroke();
  for(const[a,b,r]of[[-34,-78,40],[30,-104,38],[2,-146,46]]){blob(c,x+a*k,y+b*k,r*k,15*k,'#5a1a2b');blob(c,x+a*k-4*k,y+b*k-5*k,r*.8*k,8*k,'#7d2a38')}}
function paint(c){c.setTransform(DPR,0,0,DPR,0,0);
  let q=c.createLinearGradient(0,0,0,GY);q.addColorStop(0,'#d9431f');q.addColorStop(1,'#f79a55');c.fillStyle=q;c.fillRect(0,0,W,H);
  const R=Math.min(W*.49,GY*.47,360),mx=W/2,my=GY*.49;
  blob(c,mx,my,R*1.13,R*1.13,'#f0703c');blob(c,mx,my,R,R,'#fff1cf');
  c.save();c.beginPath();c.arc(mx,my,R,0,7);c.clip();
  for(const[a,b,r]of[[-.62,-.1,.17],[.6,-.28,.13],[.7,.2,.2],[-.45,.38,.13],[-.72,-.42,.07]])blob(c,mx+a*R,my+b*R,r*R,r*R,'#fbe2ae');
  c.restore();
  for(const[a,b,k,f]of[[.09,.2,1,'#fbb67c'],[.93,.13,.9,'#f8a568'],[.86,.46,1.2,'#fcc48f'],[.05,.55,1.1,'#f9ad70']])cloud(c,W*a,GY*b,k*Math.min(S,1.2),f);
  hill(c,GY-62*S,70*S,1,'#d5573a');hill(c,GY-34*S,56*S,3.4,'#b03a34');
  if(W>560){pine(c,W*.09,GY-14*S,S*1.15);pine(c,W*.92,GY-10*S,S*1.4)}
  hill(c,GY-12*S,16*S,5,'#8a2831');
  c.fillStyle='#3d0f1d';c.fillRect(0,GY,W,PH);c.fillStyle='#5a1a2b';c.fillRect(0,GY,W,5)}
const ease=x=>x<0?0:x>1?1:x*x*(3-2*x);
function rabbit(side,bob,tm){g.save();if(side)g.scale(-1,1);const a=arm[side],hit=a<.05?1:1-ease((a-.05)/.2),droop=sad[side]<.5?1:0,vest=side?'#ffc93c':'#1f9f8a',vest2=side?'#e39a12':'#157a6b';
  const line='#5a1a2b';blob(g,-150,2,52,9,'#5a182555');
  g.translate(0,bob*4+hit*3);
  blob(g,-188,-26,13,13,'#ffe9d2');
  blob(g,-150,-44,42,46,'#e9cdb8');blob(g,-146,-46,40,45,'#fffaf0');
  g.save();g.beginPath();g.ellipse(-148,-46,43,47,0,0,7);g.clip();g.fillStyle=vest;g.fillRect(-200,-84,100,50);g.fillStyle=vest2;g.fillRect(-200,-84,22,50);g.fillStyle='#fffaf0';g.fillRect(-124,-84,7,50);g.restore();
  blob(g,-168,-3,22,10,'#e9cdb8');blob(g,-128,-3,22,10,'#fffaf0');
  g.save();g.translate(-142,-118+hit*4);
  for(const[x,r]of[[-16,-.22],[12,.1]]){g.save();g.translate(x,-26);g.rotate(r-(droop?.75:0)-hit*.18+bob*.05);blob(g,0,-34,12,38,'#e9cdb8');blob(g,2,-34,10.5,37,'#fffaf0');blob(g,2,-32,5,27,'#f7a99a');g.restore()}
  blob(g,-3,0,41,36,'#e9cdb8');blob(g,1,-1,39,35,'#fffaf0');
  g.strokeStyle=line;g.fillStyle=line;g.lineWidth=3.2;g.lineCap='round';
  if(droop){for(const x of[2,26]){g.beginPath();g.moveTo(x-5,-7);g.lineTo(x+4,-2);g.stroke()}}
  else if(hit>.3||tm%3.4<.12){for(const x of[2,26]){g.beginPath();g.arc(x,-1,5,Math.PI*1.1,Math.PI*1.9);g.stroke()}}
  else for(const x of[2,26]){blob(g,x,-4,4.2,5.4,line);blob(g,x+1.4,-6,1.5,1.7,'#fff')}
  blob(g,-8,9,8,5,'#ffb7a3');blob(g,32,9,6,5,'#ffb7a3');blob(g,15,4,3.4,2.4,'#e4572e');
  g.lineWidth=2.4;g.beginPath();if(droop)g.arc(15,15,4,Math.PI*1.1,Math.PI*1.9);else{g.arc(11.5,8,3.6,.1,Math.PI-.3);g.moveTo(22,8);g.arc(18.5,8,3.6,.1,Math.PI-.3)}g.stroke();
  g.restore();
  const ang=-1.75+1.82*hit;g.save();g.translate(-112,-120);g.rotate(ang);
  box(g,-20,-4,112,8,4,'#a8622f');box(g,-20,-4,112,3,2,'#cf8a4c');
  box(g,70,-34,34,68,8,'#8f4d25');box(g,70,-34,12,68,6,'#c07a3f');box(g,70,-22,34,5,0,'#6e3518');box(g,70,17,34,5,0,'#6e3518');g.restore();
  g.lineWidth=17;g.strokeStyle=vest2;g.beginPath();g.moveTo(-134,-78);g.quadraticCurveTo(-112,-82,-113,-108);g.stroke();blob(g,-112,-118,10,10,'#fffaf0');
  g.restore()}
function mortar(prog){blob(g,0,4,76,11,'#5a182555');
  g.fillStyle='#8f4d25';g.beginPath();g.moveTo(-62,-78);g.bezierCurveTo(-56,-34,-26,-40,-30,-22);g.quadraticCurveTo(-50,-14,-50,4);g.lineTo(50,4);g.quadraticCurveTo(50,-14,30,-22);g.bezierCurveTo(26,-40,56,-34,62,-78);g.fill();
  g.save();g.clip();g.fillStyle='#c07a3f';g.beginPath();g.moveTo(-62,-80);g.bezierCurveTo(-50,-20,-16,-40,-22,-20);g.lineTo(-36,6);g.lineTo(-60,6);g.lineTo(-70,-80);g.fill();g.fillStyle='#6e3518';g.fillRect(-70,-62,140,5);g.restore();
  blob(g,0,-78,62,13,'#c98a50');blob(g,0,-76,53,9,'#5e2c14');
  if(mode=='result')return tray();
  const k=squash<.3?Math.sin(squash/.3*Math.PI)*(1-squash/.3):0,w=45+k*9,h=22-k*11;
  blob(g,0,-80,w,h,'#ecd3b2');blob(g,-2,-83,w-3,h-3,'#fffaf0');
  const grains=Math.round(14*(1-prog));for(let i=0;i<grains;i++)blob(g,((i*37)%66)-33,-84+((i*23)%15)-7,4,2.2,'#e6c79d',i);
  blob(g,-16,-91+k*8,11,3.4,'#ffffff')}
function tray(){let i=0;for(let r=4,y=-94;r>0&&i<pieces;r--,y-=23)for(let c=0;c<r&&i<pieces;c++,i++){const x=(c-(r-1)/2)*29;
  box(g,x-15,y-10,30,24,7,'#c98f35');box(g,x-15,y-11,29,20,7,'#efc063');blob(g,x-5,y-6,5,2,'#fbe0a0');blob(g,x+6,y+1,1.4,1.4,'#c98f35');blob(g,x-3,y+4,1.4,1.4,'#c98f35')}}
function cake(x,y,r,side,two){const a=side?'#ffc93c':'#35c2a8',b=side?'#d98f10':'#187f6e';
  if(two){g.strokeStyle='#fff';g.lineWidth=4;g.beginPath();g.arc(x,y,r+5,0,7);g.stroke()}
  blob(g,x,y+3,r,r,b);blob(g,x,y-1,r,r-1,a);blob(g,x-r*.3,y-r*.5,r*.36,r*.18,'#ffffffb0',-.4);
  g.strokeStyle=g.fillStyle='#3d0f1d';g.lineWidth=2.2;blob(g,x-r*.3,y,2.3,3,'#3d0f1d');blob(g,x+r*.3,y,2.3,3,'#3d0f1d');g.beginPath();g.arc(x,y+3,3.6,.2,Math.PI-.2);g.stroke()}
function track(t){const cx=W/2,y=GY+(H<480?36:48),r=H<480?19:23,gap=r+14,far=Math.min(cx,520);
  box(g,0,y-r-9,W,r*2+18,0,'#2a0813');
  for(const s of[0,1]){const x=cx+(s?gap:-gap),h=arm[s]<.12;g.lineWidth=h?6:4;g.strokeStyle=s?'#ffc93c':'#35c2a8';g.beginPath();g.arc(x,y,r+4,0,7);if(h){g.fillStyle=s?'#ffc93c66':'#35c2a866';g.fill()}g.stroke()}
  for(let i=notes.length-1;i>=0;i--){const n=notes[i],d=n.t-t;if(n.done||d>song.lead*1.4||d<-.2)continue;
    const x=cx+(n.side?1:-1)*(gap+Math.max(d,-.06)*(far-gap)/song.lead);if(x>-40&&x<W+40){g.globalAlpha=d<0?Math.max(0,1+d*7):1;cake(x,y,r,n.side,n.two);g.globalAlpha=1}}
  const p=Math.max(0,Math.min(1,t/len(song)));g.fillStyle='#ffc93c';g.fillRect(0,GY,W*p,5)}
function frame(ts){requestAnimationFrame(frame);now=performance.now();const dt=Math.min(.05,(now-last)/1000);last=now;if(!W||!H)return;
  let t=0,bpm=92,prog=.35;const held=!$('pause').hidden||counting;
  if(mode=='play'){t=clock();bpm=song.bpm;prog=notes.length?(st.p+st.g)/notes.length:0;
    if(!held){for(const n of notes)if(!n.done&&t>n.t+GOOD)judge(n,'m',0);if(t>len(song)+.9){finish();}}}
  else{t=now/1000;if(mode=='menu'){const b=t*bpm/60,k=b|0;if(k!=frame.k){frame.k=k;if(!calm){arm[k&1]=0;squash=0}}}}
  if(!held){for(const a of[arm,sad]){a[0]+=dt;a[1]+=dt}squash+=dt;if(word)word.t+=dt}
  g.setTransform(1,0,0,1,0,0);g.drawImage(bg,0,0);g.setTransform(DPR,0,0,DPR,0,0);
  const bob=calm?0:Math.abs(Math.sin(t*bpm/60*Math.PI));
  g.save();g.translate(W/2,GY-12*S);g.scale(S,S);
  mortar(prog);rabbit(0,bob,now/1000);rabbit(1,bob,now/1000+1);
  for(const p of parts){p.l+=dt;p.vy+=900*dt;p.x+=p.vx*dt;p.y+=p.vy*dt;g.globalAlpha=Math.max(0,1-p.l/.6);blob(g,p.x,p.y,p.r,p.r,'#fff');g.globalAlpha=1}parts=parts.filter(p=>p.l<.6);
  if(mode=='play'){g.textAlign='center';g.fillStyle='#3d0f1d';const f=n=>g.font=n+'px Jua,"Malgun Gothic",sans-serif';
    const beats=t<0?Math.ceil(-t*bpm/60):0;
    if(counting||beats){f(76);g.fillText(counting||Math.min(4,beats),0,-262)}
    else{if(st.combo>1){const k=word?Math.max(0,1-word.t/.12)*8:0;f(62+k);g.fillText(st.combo,0,-272);f(18);g.fillText('콤보',0,-250)}
      if(word&&word.t<.6){f(27);g.fillStyle=word.c;g.fillText(word.s,0,-218)}}}
  g.restore();
  if(mode=='play')track(t)}

/* ---------- 입력 ---------- */
const KEY={KeyF:0,ArrowLeft:0,KeyD:0,KeyJ:1,ArrowRight:1,KeyK:1};
addEventListener('keydown',e=>{if(e.ctrlKey||e.metaKey||e.altKey)return;
  if(e.code=='Escape'&&mode=='play'){e.preventDefault();$('pause').hidden?pause():resume();return}
  if(e.code in KEY&&mode=='play'&&$('pause').hidden){e.preventDefault();if(!e.repeat)press(KEY[e.code],e.timeStamp)}});
$('stage').addEventListener('pointerdown',e=>{if(mode!='play'||e.target.closest('button'))return;e.preventDefault();press(e.clientX<W/2?0:1,e.timeStamp)});
$('stage').addEventListener('contextmenu',e=>mode=='play'&&e.preventDefault());
$('stop').onclick=pause;$('resume').onclick=resume;$('retry').onclick=$('again').onclick=()=>play(song);$('quit').onclick=$('list').onclick=home;
$('minus').onclick=()=>setOff(offset-10);$('plus').onclick=()=>setOff(offset+10);
addEventListener('blur',pause);document.addEventListener('visibilitychange',()=>document.hidden&&pause());
setOff(offset);songs();show('menu');const ro=new ResizeObserver(layout);ro.observe($('stage'));ro.observe($('panel'));
requestAnimationFrame(frame);
}

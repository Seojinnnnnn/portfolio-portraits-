# coding: utf-8
import json
from pathlib import Path
p = Path(__file__).parent
from contextlib import redirect_stdout
import io,runpy
with redirect_stdout(io.StringIO()):
    build=runpy.run_path(str(p/'build_fullpage.py'))
    categories=build['classified']
categories=[['격자 배치','좌우 분할'],['슬라이드'],['격자 배치'],['좌우 분할','세로 연속'],['세로 연속']]+categories
roster = json.loads((p/'roster.json').read_text())[1:]
names = {r[4].replace('www.','').rstrip('/'): r[1] for r in roster}
nodes = []
for path in sorted((p/'fullpage').glob('*.json'), key=lambda f: (not f.stem.isdigit(), int(f.stem) if f.stem.isdigit() else f.stem)):
    d = json.loads(path.read_text())
    nodes.append([d.get('name') or names.get(d['url'].replace('www.','').rstrip('/')),1280,d['height'],[[e['rect'][k] for k in ('x','y','w','h')]+[e.get('text','') if not e.get('kind') else '',e.get('kind'),e.get('style',{}).get('font-size')] for e in d['elements']],d["url"],categories[len(nodes)], build["presentation_traits"][len(nodes)], d.get('analysis'), d.get('display_name')])
html = '''<!doctype html><html lang="ko"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>분석 화면 공간</title>
<style>*{box-sizing:border-box}body{margin:0;background:#000;color:white;font:600 15px system-ui}header{position:fixed;z-index:2;inset:0 0 auto;display:flex;gap:18px;align-items:center;padding:16px;background:#000}a,button{color:inherit}button{background:none;border:1px solid #aaa;padding:4px 8px;cursor:pointer}canvas{display:block;width:100vw;height:100dvh}output{position:fixed;bottom:16px;left:16px;background:#000;padding:6px;pointer-events:none}#reading{position:fixed;z-index:3;right:16px;top:65px;width:min(350px,calc(100vw - 32px));max-height:calc(100dvh - 85px);overflow:auto;background:#fff;color:#111;padding:16px}#reading{background:#000;color:#eee;border:1px solid #333}#reading dd[data-tone]{display:table;background:var(--tone);color:#111;padding:2px 6px}#reading dt{color:#aaa!important}#reading dl{margin:0}#reading dt{font-size:12px;color:#555;margin-top:12px}#reading dd{margin:3px 0}#reading article{border-top:1px solid #ddd;margin-top:14px}#reading h2{font-size:17px;margin:0}#reading button{float:right}#reading a{font-size:12px}#category-key{position:fixed;z-index:2;bottom:0;left:0;right:0;background:#000;padding:10px 16px;display:flex;flex-wrap:wrap;gap:6px 16px;font-size:12px;color:#aaa}#category-key strong{color:white}output{bottom:64px}#studio-index{position:fixed;z-index:2;top:58px;bottom:55px;left:0;width:min(180px,29vw);overflow:auto;background:#000;padding:8px 12px}#studio-index button{display:block;width:100%;border:0;text-align:left;padding:3px 0;font:600 14px/1.2 system-ui;color:#aaa}#studio-index button:hover,#studio-index button[aria-pressed=true]{color:#fff}canvas{margin-left:min(180px,29vw);width:calc(100vw - min(180px,29vw))}output{left:min(190px,31vw)}#space-track{margin-left:min(180px,29vw);overflow-x:auto}#space-track canvas{margin-left:0;position:sticky;left:0}#space-track::after{content:"";display:block;width:var(--track-width,100%);height:1px}#integrated-comparison{display:block;width:100%;height:100dvh;border:0;background:#fff;position:relative;z-index:4;scroll-margin-top:58px}.analysis-sentence{line-height:1.9}.sentence-chip{background:var(--chip-color);color:#111;padding:1px 4px;box-decoration-break:clone;-webkit-box-decoration-break:clone}.sentence-chip{display:inline-block;line-height:20px;padding:0 6px;border:1px solid transparent;vertical-align:baseline}.principle-chip{border-radius:999px}.effect-chip{background:transparent;color:var(--chip-color);border:1px solid var(--chip-color)}button,strong,#reading h2{font-weight:600}</style>
<style>
#focus-graph{position:fixed;z-index:1;inset:60px 382px 52px min(180px,29vw);overflow:auto;container-type:inline-size;pointer-events:none}
#focus-graph button,#focus-graph .focus-root,#focus-graph .sentence-chip{pointer-events:auto}
#focus-graph.is-zoomed{pointer-events:auto;cursor:grab;scrollbar-width:none}
#focus-graph.is-dragging,#focus-graph.is-dragging *{cursor:grabbing;user-select:none}
#focus-motion{position:fixed;z-index:2;inset:0;margin:0;width:100vw;height:100dvh;pointer-events:none}
#focus-motion[hidden]{display:none}
#focus-graph.is-moving [data-preview]{visibility:hidden}
.focus-scene{position:relative;isolation:isolate;min-height:100%;display:grid;grid-template-rows:minmax(235px,1fr) auto;gap:24px;padding:16px 16px 24px}
#focus-graph .focus-lines{position:absolute;inset:0;z-index:-1;margin:0;width:100%;height:100%;pointer-events:none}
.focus-center{position:relative;display:grid;place-items:center;min-width:0}
.focus-orbit{position:absolute;inset:0}
.orbit-site{position:absolute;display:grid;place-items:center;transform:translate(-50%,-50%);background:transparent;border:1px solid transparent;padding:2px}
.orbit-site:hover,.orbit-site:focus-visible{border-color:#eee;background:#000;z-index:2}
.focus-root{position:relative;z-index:1;display:grid;place-items:center;min-width:0;background:#000;padding:4px}
#focus-graph .orbit-site svg,#focus-graph .focus-root svg{position:static;margin:0;width:auto;height:auto;max-width:100%;max-height:100%;object-fit:contain;background:#fff}
.focus-flow{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:15px;align-items:start}
.focus-step{display:grid;justify-items:center;align-content:start;gap:5px;min-width:0}
.focus-step .sentence-chip,.analysis-sentence .sentence-chip{max-width:100%;overflow-wrap:anywhere}
.focus-step .sentence-chip{background-color:var(--chip-color);font-size:13px;text-align:center;word-break:keep-all;background-clip:padding-box}
.focus-step .effect-chip{background:#000}
.sentence-chip.principle-chip{padding-inline:9px}
@container (max-width:440px){
 .focus-flow{grid-template-columns:minmax(0,1fr);justify-items:center;gap:16px;pointer-events:auto}
}
@media(max-width:1020px){
 body.has-focus #category-key{visibility:hidden}
}
#focus-graph{right:0;bottom:16px}
.focus-scene{height:100%;grid-template:auto minmax(0,1fr) / minmax(0,1fr);gap:16px;padding:8px 14px 8px 8px}
.focus-center{grid-row:2;height:100%}
.focus-root{display:block;padding:0;background:transparent;overflow:auto;overscroll-behavior:contain;touch-action:pan-y;scrollbar-width:thin}
#focus-graph .focus-root svg{width:100%!important;height:auto!important;max-height:none;background:#fff}
.orbit-site,.orbit-site:hover,.orbit-site:focus-visible{border:0;background:transparent;padding:0}
.orbit-site:hover canvas{filter:brightness(.83)}
.focus-flow{position:absolute;inset:0;display:block;pointer-events:none}
.connection-label{position:absolute;display:grid;justify-items:center;text-align:center;width:max-content;max-width:min(210px,65vw);font:600 12px/1.35 system-ui;pointer-events:auto}
.connection-label .sentence-chip{max-width:100%;line-height:1.4;overflow-wrap:anywhere;padding-block:3px}
#connection-tooltip{position:fixed;z-index:4;pointer-events:none;max-width:min(230px,80vw);white-space:normal;text-align:center;background:#000;font:600 12px/1.4 system-ui;padding:4px 6px}
#connection-tooltip[hidden]{display:none}
#reading{inset:68px 14px auto auto;border:0;background:transparent;padding:0}
#focus-graph #reading{position:relative;inset:auto;width:100%;min-width:0;max-height:none;overflow:visible;grid-row:1;pointer-events:auto}
#focus-graph #reading:not([hidden]){display:grid;justify-items:center;gap:8px;text-align:center}
#focus-graph #reading .sentence-chip{max-width:100%;overflow-wrap:anywhere}
#reading h2 a{font:inherit;color:inherit;text-decoration:none}
#reading h2 a:hover{text-decoration:underline}
@media(max-width:700px){
 #reading{top:58px;right:8px;width:min(72vw,310px)}
}
#reading p{margin:4px 0}
body.has-focus #category-key{display:none}
.analysis-chain{display:flex;width:100%;justify-content:center;align-items:center;flex-wrap:wrap;gap:8px 15px;margin:0;font-size:13px}
.analysis-chain>div{position:relative;display:flex;justify-content:center;align-items:center;flex-wrap:wrap;gap:5px;max-width:calc((100% - 15px)/2)}
.orbit-site:is(:hover,:focus-visible)::after{content:attr(data-caption);position:absolute;bottom:100%;background:#000;color:white;white-space:nowrap;padding:3px 6px}
#taste-view{position:fixed;inset:60px 0 0;z-index:2;overflow:auto;background:#000;padding:clamp(16px,4vw,56px)}
#taste-view[hidden]{display:none}
.taste-active #studio-index,.taste-active #category-key,.taste-active #arrange,.taste-active #plus,.taste-active #minus{display:none}
#taste-heading{margin:0 0 8px;font-size:clamp(23px,3vw,38px)}
.taste-columns{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(20px,4vw,56px);margin-top:28px;max-width:1320px}
.taste-columns h2{font-size:16px;margin:0 0 12px}
#taste-step-heading{margin:12px 0 0;font-size:16px}
#taste-step-count{color:#aaa;font-size:12px;margin:0 0 4px}
.taste-chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
.taste-chips button{background:#000;color:var(--chip-color);border:1px solid var(--chip-color);font:inherit;font-size:13px;padding:3px 8px;text-align:left}
.taste-chips button[aria-pressed=true]{background:var(--chip-color);color:#111}
.taste-chips button:disabled{background:#151515;color:#898989;border-color:#444;cursor:default}
.taste-navigation{display:flex;gap:8px;margin-top:18px}
.taste-navigation button:disabled{opacity:.45;cursor:default}
#taste-reset{margin-bottom:8px;font:inherit;font-size:12px}
#taste-reset:disabled{opacity:.45;cursor:default}
#taste-status{font-size:13px;color:#bbb;margin:0 0 10px}
#taste-results{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,195px),1fr));gap:20px 14px}
.taste-result{display:grid;grid-template-rows:auto auto 1fr;align-content:start;min-width:0;gap:8px;text-align:left;border:0;border-bottom:1px solid #333;padding:0 0 12px;font:inherit}
.taste-result:hover{background:#191919}
.taste-preview{display:block;aspect-ratio:16/9;background:#fff;overflow:hidden}
.taste-preview svg{display:block;width:100%!important;height:100%!important;margin:0}
.taste-result-heading{display:flex;justify-content:space-between;align-items:baseline;gap:8px}
.taste-result-heading strong{min-width:0;overflow-wrap:anywhere}
.taste-result .taste-score{color:#eee;font-size:13px;white-space:nowrap;font-variant-numeric:tabular-nums}
.taste-explanation{display:block;color:#ddd;font-size:13px;line-height:2;overflow-wrap:anywhere}
.taste-explanation .sentence-chip{margin:2px 0;max-width:100%;vertical-align:middle;font-size:11px;line-height:1.4;padding-block:2px;overflow-wrap:anywhere}
#view-dock{position:fixed;z-index:2;inset:auto 0 0;background:#000;pointer-events:none}
#category-key{position:static;padding:8px 16px}
#view-guide{position:static;display:block;padding:8px 16px;font:500 12px/1.45 system-ui;color:#ddd}
#focus-graph{bottom:calc(var(--guide-height,40px) + 6px)}
#studio-index,#taste-view{bottom:var(--guide-height,40px)}
@media(max-width:640px){.taste-columns{grid-template-columns:minmax(0,1fr)}}
</style>
<header><strong>분석 화면 공간</strong><button id="taste-open" type="button" aria-controls="taste-view" aria-pressed="false">취향으로 찾기</button><button id="arrange" >일렬 비교로 이동</button><div style="margin-left:auto;display:flex;gap:8px"><button id="plus" aria-label="확대">+</button><button id="minus" aria-label="축소">−</button></div></header><nav id="studio-index" aria-label="디자이너 명단"></nav><aside id="reading" hidden></aside><div id="space-track"><canvas aria-label="홈페이지 분석 화면을 보여주는 공간"></canvas></div><section id="focus-graph" aria-label="포트폴리오 관계도" hidden>
 <div class="focus-scene">
  <canvas class="focus-lines" aria-hidden="true"></canvas>
  <div class="focus-center">
   <div class="focus-orbit" aria-label="주변 포트폴리오"></div>
   <div class="focus-root" role="region" tabindex="0"></div>
  </div>
  <div class="focus-flow" aria-label="카테고리, 특징, 편집디자인 원리, 예상 효과"></div>
 </div>
</section><canvas id="focus-motion" aria-hidden="true" hidden></canvas><span id="connection-tooltip" class="sentence-chip effect-chip" style="--chip-color:#ff755e" role="tooltip" hidden></span><footer id="view-dock"><output id="view-guide" aria-live="polite"></output><nav id="category-key" aria-label="배치 카테고리"></nav></footer>

<section id="taste-view" aria-labelledby="taste-heading" hidden>
 <h1 id="taste-heading" tabindex="-1">취향으로 찾기</h1>
 <p>마음에 드는 분석 태그를 골라보세요. 고른 태그와 많이 겹치는 스튜디오가 먼저 나와요.</p>
 <div class="taste-columns">
  <section aria-labelledby="taste-tags-heading">
   <h2 id="taste-tags-heading">분석 태그</h2>
   <button id="taste-reset" type="button" disabled>선택 지우기</button>
   <p id="taste-step-count"></p>
   <h3 id="taste-step-heading" tabindex="-1"></h3>
   <div id="taste-tags"></div>
   <div class="taste-navigation">
    <button id="taste-previous" type="button">이전</button>
    <button id="taste-next" type="button">다음</button>
   </div>
  </section>
  <section id="taste-results-section" aria-labelledby="taste-results-heading" hidden>
   <h2 id="taste-results-heading" tabindex="-1">취향과 어울리는 스튜디오</h2>
   <p id="taste-status" role="status"></p>
   <div id="taste-results"></div>
  </section>
 </div>
</section>
<script>
const data=__DATA__,canvas=document.querySelector('canvas'),ctx=canvas.getContext('2d');
let w,h,hover=null,pinned=null,stopped=matchMedia('(prefers-reduced-motion: reduce)').matches,elapsed=0,last=0;


let linear=false, layoutChanged=0;
let columns=7;
let zoom=1;
let graphPoints=new Set();
const groups=new Map();
const points=data.map(([name,width,height,elements,url,tags,traits,analysis,displayName],i)=>{
 
 const preview=document.createElement("canvas");preview.width=240;preview.height=Math.ceil(height*240/width);const ink=preview.getContext("2d");ink.fillStyle="#fff";ink.fillRect(0,0,preview.width,preview.height);ink.scale(240/width,240/width);for(const [x,y,w,h,text,kind] of elements){ink.fillStyle=kind?"#e8e8e8":"#111";if(kind)ink.fillRect(x,y,w,h);else if(text){ink.font="14px sans-serif";ink.fillText(text,x,y+12,Math.max(1,w));}}const point={name,width,height,preview,url,tags,traits,index:i,phase:i*.71,previous:groups.get(name)};
 point.analysis=analysis;point.displayName=displayName||name;
 groups.set(name,point);return point;
});
const rows=[4,7,10,10,10,7,4];
while(rows.reduce((count, row)=>count+row,0)<points.length)rows.splice(Math.ceil(rows.length/2),0,10);
const track=document.querySelector('#space-track');
function resize(){
 w=track.clientWidth;
 track.style.setProperty('--track-width',linear?Math.ceil(points.length*w/columns)+'px':'100%');
 canvas.style.width=w+'px';
 canvas.style.height=Math.max(innerHeight,120+rows.length*142,linear?225+Math.max(...points.map(p=>p.height))*w/columns*.82/1280:0)+'px';
 h=canvas.clientHeight;
 const ratio=Math.min(devicePixelRatio,2);
 canvas.width=Math.round(w*ratio);canvas.height=Math.round(h*ratio);
 ctx.setTransform(ratio,0,0,ratio,0,0);
}
addEventListener('resize',resize);resize();
const colors={'격자 배치':'#aaff45','좌우 분할':'#65dbff','세로 연속':'#ffc467','슬라이드':'#cfabff','단일 이미지 영역':'#ff9ac5','기타 배치':'#97aaff'};
const traitColors={'같은 크기의 이미지 영역 반복':'#b7cd86','가로·세로 이미지 혼용':'#e8b484','작품별 캡션':'#b5a8ef','작품 옆에 제작 정보':'#a4ddd2','이미지 위 작품명':'#e8a6bb','화면 폭의 90% 이상을 쓰는 이미지':'#e3d892'};
const effectColor='#ff755e';
function draw(now){
 if(!stopped&&!pinned&&!movingPreviews&&last)elapsed+=Math.min(now-last,40);last=now;
 ctx.clearRect(0,0,w,h);
 const viewWidth=w;const cell=Math.min(112,viewWidth/10),t=elapsed*.001;
 for(const p of points){
  let row=0,col=p.index;
  while(col>=rows[row]){col-=rows[row];row++;}
  const phase=p.phase+t*.3;
  p.x=viewWidth/2+((col-(rows[row]-1)/2)*cell+Math.sin(phase)*3)*zoom;
  p.y=h/2+(139+row*142+(col%3)*6+Math.cos(phase)*4-h/2)*zoom;
  const elapsedLayout=now-layoutChanged-p.index*12;
  const progress=matchMedia('(prefers-reduced-motion: reduce)').matches?1:Math.min(1,Math.max(0,elapsedLayout/520));
  const eased=1-(1-progress)**3;
  const mix=linear?eased:layoutChanged?1-eased:0;
  p.mix=mix;
  const column=viewWidth/columns;
  p.x+=((p.index+.5)*column-track.scrollLeft-p.x)*mix;
  const columnTop=200;
  const base=Math.min(cell*.68/p.width,125/p.height);
  const expanded=column*.82/p.width;
  const scale=base*zoom*(1-mix)+expanded*mix;
  p.a=Math.max(2,p.width*scale);p.b=Math.max(2,p.height*scale);
  p.y+=(columnTop+p.b/2-p.y)*mix;
 }
 for(const p of points){
  if(graphPoints.has(p.index)||movingPreviews?.has(p.index))continue;
  ctx.drawImage(p.preview,p.x-p.a/2,p.y-p.b/2,p.a,p.b);
  if(p.mix>0){
   const x=p.x-p.a/2,y=p.y-p.b/2;
   ctx.globalAlpha=p.mix;
   ctx.save();ctx.beginPath();ctx.rect(x,y-135,Math.max(p.a,w/columns-8),133);ctx.clip();
   ctx.font='600 14px system-ui';ctx.fillStyle='#fff';ctx.fillText(p.displayName,x,y-112);
   ctx.font='600 12px system-ui';let tx=x,ty=y-88;
   const elements=data[p.index][3];
   const tags=[...p.tags,...p.traits,Math.round(p.height).toLocaleString()+'px','미디어 '+elements.filter(e=>e[5]).length+'개',p.index>=14&&!elements.some(e=>e[4])?'텍스트 미측정':'텍스트 '+elements.filter(e=>!e[5]).length+'개'];
   for(const tag of tags){
    const width=ctx.measureText(tag).width+10;
    if(tx>x&&tx+width>x+Math.max(p.a,w/columns-8)){tx=x;ty+=18}
    ctx.fillStyle=colors[tag]||traitColors[tag]||'#262626';ctx.fillRect(tx,ty-12,width,17);
    ctx.fillStyle=colors[tag]||traitColors[tag]?'#111':'#ddd';ctx.fillText(tag,tx+5,ty);tx+=width+4;
   }
   ctx.restore();ctx.globalAlpha=1;
  }

 }

 ctx.globalAlpha=1;
 requestAnimationFrame(draw);
}
function hit(e){return points.findLast(p=>!graphPoints.has(p.index)&&!movingPreviews?.has(p.index)&&Math.abs(e.offsetX-p.x)<=p.a/2&&Math.abs(e.offsetY-p.y)<=p.b/2)}
canvas.onpointermove=e=>{
 const next=hit(e);
 if(next!==hover){hover=next;markIndex(indexButtons.get(hover)||indexButtons.get(pinned)||overview,!!hover)}
 canvas.style.cursor=hover?'pointer':'';
};
canvas.onpointerleave=()=>{hover=null;markIndex(indexButtons.get(pinned)||overview)};
const traitRules=[
 ['같은 크기의 이미지 영역 반복','모듈과 반복','이미지 틀의 크기가 반복된다.','같은 단위로 작업을 훑고 비교할 수 있다.'],
 ['가로·세로 이미지 혼용','비례와 대비','가로형과 세로형 영역이 함께 보인다.','비율 변화가 반복에 변주를 주고 시선을 끌 수 있다.'],
 ['작품별 캡션','근접성과 정보 위계','작품마다 캡션이 가까이 배치된다.','이미지와 설명을 한 묶음으로 읽을 수 있다.'],
 ['작품 옆에 제작 정보','다단 구성','작품 옆 열에 제작 정보가 놓인다.','작품을 보던 위치에서 설명을 함께 확인할 수 있다.'],
 ['이미지 위 작품명','전경과 배경','작품명이 이미지 위에 놓인다.','제목과 작품을 동시에 인식할 수 있으며, 글자 대비에 따라 읽기 쉬움이 달라질 수 있다.'],
 ['화면 폭의 90% 이상을 쓰는 이미지','크기와 시각적 위계','화면 폭 대부분을 차지하는 이미지 영역이 있다.','큰 이미지가 다른 요소보다 먼저 눈에 들어올 수 있다.']
];
for(const point of points){
 if(!point.analysis)continue;
 const [,trait,,,,principle,,effect]=point.analysis;
 if(!traitRules.some(rule=>rule[0]===trait))traitRules.push([trait,principle,'',effect]);
 traitColors[trait]??='#b5a8ef';
}
Object.assign(colors,{'목록 중심':'#f3a6c7','열 맞춤 배치':'#e3d892'});
const interpretations={
 '격자 배치':['여러 이미지가 가로로 나란히 반복되는 줄이 보인다.','그리드와 정렬','반복되는 기준선이 작품의 위치를 예상하고 여러 작업을 훑어보는 데 도움을 줄 수 있다.'],
 '좌우 분할':['텍스트와 작품 이미지가 서로 다른 영역에 배치된다.','다단 그리드와 정보 위계','작품을 보면서 설명을 같은 화면에서 찾아 읽기 쉽도록 안내할 수 있다.'],
 '세로 연속':['이미지 영역이 한 줄씩 아래로 이어진다.','반복과 편집 리듬','스크롤에 따라 작업이 순서대로 드러나고 반복되는 배치가 읽는 흐름을 만들 수 있다.'],
 '슬라이드':['같은 위치에서 작품 이미지가 바뀐다.','순차 제시와 시각적 초점','한 번에 한 작품에 시선이 모일 수 있다.'],
 '단일 이미지 영역':['측정 가능한 이미지 영역이 한 곳이다.','시각적 초점','그 영역이 화면의 주요 진입점이 될 수 있다.']
};
const categoryEffects={
 '격자 배치':'여러 작품을 나란히 훑고 비교하기 쉽다.',
 '좌우 분할':'작품을 보면서 옆의 설명을 함께 읽을 수 있다.',
 '세로 연속':'스크롤을 따라 작품을 순서대로 살펴볼 수 있다.',
 '슬라이드':'한 번에 한 작품에 시선이 모일 수 있다.',
 '단일 이미지 영역':'한 이미지에 먼저 시선이 머물 수 있다.',
 '목록 중심':'작품명이나 연도처럼 같은 항목끼리 비교하기 쉽다.',
 '열 맞춤 배치':'이미지의 비율을 살리면서 열을 따라 훑을 수 있다.'
};
const principleColor='#65dbff';
function editingAnalysis(point){
 const category=point.tags[0];
 const ruleFor=trait=>traitRules.find(row=>row[0]===trait);
 const principles=new Set();
 for(const trait of point.traits){
  const rule=ruleFor(trait);
  if(rule)principles.add(rule[1]);
 }
 const rule=point.traits.map(ruleFor).find(Boolean);
 const basis=interpretations[category];
 const principle=point.analysis?.[5]||rule?.[1]||basis?.[1];
 const effect=(point.analysis?.[7]||rule?.[3]||basis?.[2])?.replace(/\.$/,'');
 if(principle)principles.add(principle);
 return {category,rule,basis,principle,effect,principles};
}
for(const point of points)point.editing=editingAnalysis(point);

function analysisStages(point){
 const {principle,effect}=point.editing;
 return [
  [point.tags,colors,'category'],
  [point.traits,traitColors,'feature'],
  [principle?[principle]:[],{[principle]:principleColor},'principle'],
  [effect?[effect]:[],{[effect]:effectColor},'effect']
 ];
}

function add(parent,tag,text=''){
 const element=document.createElement(tag);
 element.textContent=text;
 parent.append(element);
 return element;
}
function addChip(parent,text,color,shape){
 const chip=add(parent,'span',text);
 if(color){
  chip.className='sentence-chip';
  chip.style.setProperty('--chip-color',color);
  if(shape)chip.classList.add(shape+'-chip');
 }
 return chip;
}

const graph=document.querySelector('#focus-graph');
const scene=graph.querySelector('.focus-scene');
const lines=graph.querySelector('.focus-lines');
const root=graph.querySelector('.focus-root');
const orbit=graph.querySelector('.focus-orbit');
const flow=graph.querySelector('.focus-flow');
const connectionTooltip=document.querySelector('#connection-tooltip');
let edgePaths=[],drag=null;
let graphFrame=0;

function queueGraphPaint(){
 cancelAnimationFrame(graphFrame);
 graphFrame=requestAnimationFrame(paintGraph);
}
function paintGraph(){
 if(graph.hidden)return;
 const bounds=scene.getBoundingClientRect();
 const ratio=Math.min(devicePixelRatio,2);
 lines.width=Math.round(bounds.width*ratio);
 lines.height=Math.round(bounds.height*ratio);
 const pen=lines.getContext('2d');
 pen.scale(ratio,ratio);
 function anchor(element,side){
  const r=element.getBoundingClientRect();
  return [
   (side==='left'?r.left:side==='right'?r.right:r.left+r.width/2)-bounds.left,
   (side==='top'?r.top:side==='bottom'?r.bottom:r.top+r.height/2)-bounds.top,
  ];
 }
 const occupied=[root,reading,...orbit.children].map(el=>{const r=el.getBoundingClientRect();return [r.left-bounds.left,r.top-bounds.top,r.right-bounds.left,r.bottom-bounds.top]});
 const visible=graph.getBoundingClientRect();
 const center=anchor(root);
 const labels=[];
 edgePaths=[];
 flow.replaceChildren();
 for(const button of orbit.children){
  if(!button.dataset.tone)continue;
  const end=anchor(button);
  const dx=end[0]-center[0],dy=end[1]-center[1],distance=Math.hypot(dx,dy)||1;
  const bend=Math.min(46,distance*.17);
  const control=[center[0]+dx*.5-dy/distance*bend,center[1]+dy*.5+dx/distance*bend];
  pen.strokeStyle=button.dataset.tone;
  pen.globalAlpha=.72;pen.lineWidth=1;
  const path=new Path2D();
  path.moveTo(...center);
  path.quadraticCurveTo(...control,...end);
  pen.stroke(path);
  if(button.dataset.effect)edgePaths.push({path,effect:button.dataset.effect});
  if(orbitZoom>1.04){
   const group=add(flow,'div');
   group.className='connection-label';
   addChip(group,button.dataset.label,button.dataset.tone,button.dataset.shape);
   if(button.dataset.effect){
    group.dataset.effect=button.dataset.effect;
    group.tabIndex=0;
    group.setAttribute('role','group');
    group.setAttribute('aria-label',button.dataset.label+' · '+button.dataset.effect);
    group.onfocus=()=>{
     const box=group.getBoundingClientRect();
     showConnectionEffect(group.dataset.effect,box.left+box.width/2,box.bottom);
    };
    group.onblur=hideConnectionEffect;
   }
   labels.push({group,end,control});
  }
 }
 const stages=[...reading.querySelectorAll('.analysis-chain > div')];
 const firstChip=stages[0]?.firstElementChild;
 if(firstChip){
  const [x,y]=anchor(root,'top'),[tx,ty]=anchor(firstChip,'bottom');
  const mid=(y+ty)/2;
  pen.strokeStyle=firstChip.style.getPropertyValue('--chip-color')||'#aaa';
  pen.globalAlpha=1;
  pen.beginPath();
  pen.moveTo(x,y);
  pen.bezierCurveTo(x,mid,tx,mid,tx,ty);
  pen.stroke();
 }
 for(let i=1;i<stages.length;i++){
  const previous=stages[i-1],next=stages[i];
  const [x,y]=anchor(previous,'right'),[tx,ty]=anchor(next,'left');
  pen.strokeStyle=previous.style.getPropertyValue('--stage-color')||'#aaa';
  pen.beginPath();
  if(tx>x&&Math.abs(y-ty)<8){
   pen.moveTo(x,y);
   pen.lineTo(tx,ty);
  }else{
   const [sx,sy]=anchor(previous,'bottom'),[ex,ey]=anchor(next,'top');
   const mid=(sy+ey)/2;
   pen.moveTo(sx,sy);
   pen.bezierCurveTo(sx,mid,ex,mid,ex,ey);
  }
  pen.stroke();
 }
 const measurements=labels.map(label=>({...label,width:label.group.offsetWidth,height:label.group.offsetHeight}));
 for(const {group,end,control,width,height} of measurements){
  let position;
  for(const fraction of [.66,.53,.77,.43,.86,.34,.92,.25]){
   const rest=1-fraction;
   const onCurve=i=>rest*rest*center[i]+2*rest*fraction*control[i]+fraction*fraction*end[i];
   const x=onCurve(0)-width/2,y=onCurve(1)-height/2;
   if(x+bounds.left<visible.left+8||x+width+bounds.left>visible.right-8||
      y+bounds.top<visible.top+8||y+height+bounds.top>visible.bottom-8)continue;
   if(occupied.some(([l,t,r,b])=>x<r+14&&x+width>l-14&&y<b+14&&y+height>t-14))continue;
   position={x,y};break;
  }
  if(!position){group.remove();continue}
  const {x,y}=position;
  occupied.push([x,y,x+width,y+height]);
  group.style.left=x+'px';
  group.style.top=y+'px';
 }

}
graph.addEventListener('scroll',()=>{
 hideConnectionEffect();
 queueGraphPaint();
},{passive:true});
function hideConnectionEffect(){connectionTooltip.hidden=true;}
function showConnectionEffect(effect,x,y){
 if(!effect){hideConnectionEffect();return;}
 if(connectionTooltip.textContent!==effect)connectionTooltip.textContent=effect;
 connectionTooltip.hidden=false;
 const width=connectionTooltip.offsetWidth,height=connectionTooltip.offsetHeight;
 connectionTooltip.style.left=Math.max(8,Math.min(innerWidth-width-8,x-width/2))+'px';
 connectionTooltip.style.top=(y+height+14<innerHeight?y+12:Math.max(8,y-height-12))+'px';
}
function pointInGraph(x,y){
 const r=graph.getBoundingClientRect();
 return x>=r.left&&x<=r.right&&y>=r.top&&y<=r.bottom;
}
window.addEventListener('pointermove',event=>{
 if(graph.hidden||drag||graph.classList.contains('is-moving')||!pointInGraph(event.clientX,event.clientY)){
  hideConnectionEffect();return;
 }
 const label=event.target.closest('.connection-label');
 if(label){
  const box=label.getBoundingClientRect();
  showConnectionEffect(label.dataset.effect,box.left+box.width/2,box.bottom);
  return;
 }
 if(event.target.closest('.focus-root,.orbit-site,#reading')){
  hideConnectionEffect();return;
 }
 const r=scene.getBoundingClientRect(),pen=lines.getContext('2d');
 pen.save();
 pen.setTransform(1,0,0,1,0,0);
 pen.lineWidth=12;
 const edge=edgePaths.find(({path})=>pen.isPointInStroke(path,event.clientX-r.left,event.clientY-r.top));
 pen.restore();
 showConnectionEffect(edge?.effect,event.clientX,event.clientY);
});
document.addEventListener('pointerleave',hideConnectionEffect);
graph.addEventListener('pointerdown',event=>{
 if(orbitZoom<=1||event.button!==0||event.target.closest('button,a,.focus-root,.connection-label,#reading'))return;
 drag={id:event.pointerId,x:event.clientX,y:event.clientY,left:graph.scrollLeft,top:graph.scrollTop};
 graph.setPointerCapture(event.pointerId);
 graph.classList.add('is-dragging');
 hideConnectionEffect();
 event.preventDefault();
});
graph.addEventListener('pointermove',event=>{
 if(drag?.id!==event.pointerId)return;
 graph.scrollTo(drag.left+drag.x-event.clientX,drag.top+drag.y-event.clientY);
});
graph.addEventListener('lostpointercapture',()=>{
 drag=null;
 graph.classList.remove('is-dragging');
});
new ResizeObserver(()=>{layoutOrbit();queueGraphPaint();}).observe(orbit);
function graphPreview(parent,point,maxWidth,maxHeight,crop=true){
 const ns='http://www.w3.org/2000/svg';
 const thumbnail=document.createElementNS(ns,'svg');
 parent.append(thumbnail);
 const sourceHeight=crop?Math.min(point.height,point.width*maxHeight/maxWidth):point.height;
 thumbnail.setAttribute('viewBox','0 0 '+point.width+' '+sourceHeight);
 thumbnail.style.aspectRatio=point.width+' / '+sourceHeight;
 const scale=Math.min(maxWidth/point.width,maxHeight/sourceHeight);
 thumbnail.style.width=Math.max(2,point.width*scale)+'px';
 thumbnail.style.height=Math.max(2,sourceHeight*scale)+'px';
 thumbnail.dataset.preview=point.index;
 thumbnail.dataset.crop=sourceHeight*point.preview.width/point.width;
 thumbnail.setAttribute('aria-hidden','true');
 for(const [x,y,w,h,text,kind,font] of data[point.index][3]){
  if(y>=sourceHeight||y+h<=0)continue;
  const el=document.createElementNS(ns,kind?'rect':'text');
  el.setAttribute('x',x);
  const size=parseFloat(font)||14;
  el.setAttribute('y',kind?y:y+size*.85);
  if(kind){
   el.setAttribute('width',w);el.setAttribute('height',h);el.setAttribute('fill','#e8e8e8');
  }else{
   el.setAttribute('font-size',size);el.setAttribute('font-family','sans-serif');el.setAttribute('font-weight','400');el.textContent=text;
  }
  thumbnail.append(el);
 }
 return thumbnail;
}
let orbitZoom=1;
function zoomOrbit(value){
 const next=Math.min(2.5,Math.max(1,value));
 if(next===orbitZoom)return;
 const scale=next/orbitZoom;
 const x=graph.scrollLeft+graph.clientWidth/2,y=graph.scrollTop+graph.clientHeight/2;
 orbitZoom=next;
 graph.classList.toggle('is-zoomed',next>1);
 hideConnectionEffect();
 scene.style.width=next*100+'%';
 scene.style.minHeight=graph.clientHeight*next+'px';
 layoutOrbit();
 graph.scrollTo(x*scale-graph.clientWidth/2,y*scale-graph.clientHeight/2);
 queueGraphPaint();
 queueGuide();
}
window.addEventListener('wheel',event=>{
 if(graph.hidden||(!event.ctrlKey&&root.contains(event.target)))return;
 const r=graph.getBoundingClientRect();
 if(event.clientX<r.left||event.clientX>r.right||event.clientY<r.top||event.clientY>r.bottom)return;
 event.preventDefault();
 zoomOrbit(orbitZoom*Math.exp(-Math.max(-120,Math.min(120,event.deltaY*(event.deltaMode===1?16:1)))*.0025));
},{passive:false});
function layoutOrbit(){
 if(graph.hidden)return;
 const w=orbit.clientWidth,h=orbit.clientHeight;
 if(!w||!h)return;
 const cw=Math.min(w*.28,h*.95),ch=cw*9/16;
 root.style.width=cw+'px';root.style.height=ch+'px';
 const buttons=[...orbit.children];
 const related=buttons.filter(button=>Number(button.dataset.similarity)>0);
 const unrelated=buttons.filter(button=>Number(button.dataset.similarity)===0)
  .sort((a,b)=>Math.cos(Number(a.dataset.angle))-Math.cos(Number(b.dataset.angle)));
 const split=Math.ceil(unrelated.length/2);
 let step=Math.min(88*orbitZoom,Math.sqrt(w*h/(buttons.length+1)));
 let placed=[],edgeSize=0;
 while(true){
  const slots=[];
  placed=[];
  edgeSize=split?Math.min(step*.64,h/split*.86):0;
  const pitch=step*.36;
  const cols=Math.ceil(w/pitch),rows=Math.ceil(h/pitch);
  const radiusX=(w*.9+Math.min(w,h)*.1)/2-step*.45;
  const radiusY=h/2-step*.45;
  const gap=step*.12;
  for(let row=0;row<rows;row++)for(let col=0;col<cols;col++){
   const phase=row*37+col*19;
   const x=(col-(cols-1)/2+(row%2-.5)*.4+Math.sin(phase)*.12)*pitch;
   const y=(row-(rows-1)/2+Math.cos(phase)*.12)*pitch;
   const d=(Math.abs(x/radiusX)**2.7+Math.abs(y/radiusY)**2.7)**(1/2.7);
   if(d<=1)slots.push({x,y,d,angle:Math.atan2(y,x)});
  }
  for(const button of related){
   const similarity=Number(button.dataset.similarity);
   const size=step*(.60+.88*similarity**.72),half=size/2;
   const target=.99-.63*Math.sqrt(similarity);
   const angle=Number(button.dataset.angle);
   const leftLimit=-w/2+half+gap+(split?edgeSize:0);
   const rightLimit=w/2-half-gap-(unrelated.length>split?edgeSize:0);
   const clearX=cw/2+half+gap,clearY=ch/2+half+gap;
   let best=null,bestCost=Infinity;
   for(const slot of slots){
    const {x,y,d}=slot;
    if(x<leftLimit||x>rightLimit||Math.abs(y)+half+gap>h/2)continue;
    if(Math.abs(x)<clearX&&Math.abs(y)<clearY)continue;
    const cost=Math.abs(d-target)+.075*(1-Math.cos(slot.angle-angle));
    if(cost>=bestCost)continue;
    if(placed.some(card=>{
     const clearance=half+card.size/2+gap;
     return Math.abs(x-card.x)<clearance&&Math.abs(y-card.y)<clearance;
    }))continue;
    best=slot;bestCost=cost;
   }
   if(!best)break;
   placed.push({...best,button,size});
  }
  if(placed.length===related.length)break;
  step*=.9;
 }
 function placeSide(group,side){
  group.sort((a,b)=>Math.sin(Number(a.dataset.angle))-Math.sin(Number(b.dataset.angle)))
   .forEach((button,i)=>{
    const x=side*(w-edgeSize)/2,y=h*((i+.5)/group.length-.5);
    place(button,{x,y},edgeSize);
    button.style.justifyItems=side<0?'start':'end';
   });
 }
 placeSide(unrelated.slice(0,split),-1);
 placeSide(unrelated.slice(split),1);
 for(const card of placed)place(card.button,card,card.size);
 function place(button,slot,size){
  button.style.left=w/2+slot.x+'px';button.style.top=h/2+slot.y+'px';
  button.style.width=button.style.height=size+'px';
  const preview=button.firstElementChild,point=points[Number(preview.dataset.preview)];
  const scale=size/Math.max(point.width,point.height);
  preview.style.width=point.width*scale+'px';
  preview.style.height=point.height*scale+'px';
 }

}
function showOrbit(point,positions){
 orbit.replaceChildren();
 const center=positions.get(point.index).rect;
 const x=center.left+center.width/2,y=center.top+center.height/2;
 const entries=points.filter(other=>other!==point).map(other=>{
  const rect=positions.get(other.index).rect;
  const dx=rect.left+rect.width/2-x,dy=rect.top+rect.height/2-y;
  const categories=point.tags.filter(t=>!['미디어 배치 미확인','기타 배치'].includes(t)&&other.tags.includes(t));
  const traits=point.traits.filter(t=>!t.includes('근거 부족')&&!t.startsWith('이미지 위치 ')&&other.traits.includes(t));
  const principles=[...point.editing.principles].filter(t=>other.editing.principles.has(t));
  const validTags=p=>p.tags.filter(t=>!['미디어 배치 미확인','기타 배치'].includes(t));
  const validTraits=p=>p.traits.filter(t=>!t.includes('근거 부족')&&!t.startsWith('이미지 위치 '));
  const union=(a,b)=>new Set([...a,...b]).size;
  const total=3*union(validTags(point),validTags(other))+2*union(validTraits(point),validTraits(other))+union(point.editing.principles,other.editing.principles);
  const similarity=total?(3*categories.length+2*traits.length+principles.length)/total:0;
  return {other,angle:Math.atan2(dy,dx),categories,traits,principles,similarity};
 }).sort((a,b)=>b.similarity-a.similarity||a.other.index-b.other.index);
 for(const {other,categories,traits,principles,angle,similarity} of entries){
  const relation=[...categories,...traits,...principles];
  const button=add(orbit,'button');
  button.type='button';
  button.className='orbit-site';button.dataset.similarity=similarity;button.dataset.angle=angle;
  button.dataset.shape=categories.length||traits.length?'category':'principle';
  if(relation.length){
   const label=relation[0];
   button.dataset.tone=colors[label]||traitColors[label]||principleColor;
   button.dataset.label=label+' · '+Math.round(similarity*100)+'%';
   const effect=categoryEffects[label]||traitRules.find(rule=>rule[0]===label)?.[3]||
    (point.editing.principle===label?point.editing.effect:null)||
    (other.editing.principle===label?other.editing.effect:null)||
    traitRules.find(rule=>rule[1]===label)?.[3];
   if(effect)button.dataset.effect=effect;
  }
  graphPreview(button,other,65,65,false);

  button.dataset.caption=other.displayName+' · '+Math.round(similarity*100)+'%';
  button.setAttribute('aria-label',[button.dataset.caption,...relation,button.dataset.effect].filter(Boolean).join(' · '));
  button.onpointerenter=()=>{
   const entry=indexButtons.get(other);
   if(entry)markIndex(entry,true);
  };
  button.onpointerleave=event=>{
   if(!event.relatedTarget?.closest?.('.orbit-site'))markIndex(indexButtons.get(pinned)||overview);
  };
  button.onclick=()=>{select(other);root.focus({preventScroll:true});};
 }
 graphPoints=new Set(points.map(({index})=>index));
 layoutOrbit();
}

const motionCanvas=document.querySelector('#focus-motion');
const motionInk=motionCanvas.getContext('2d');
let motionFrame=0;
let movingPreviews=null;
function graphPreviews(){
 return new Map([...graph.querySelectorAll('[data-preview]')].map(preview=>{
  const id=Number(preview.dataset.preview),full=preview.getBoundingClientRect();
  if(preview.parentElement!==root)return [id,{rect:full,crop:Number(preview.dataset.crop),offset:0}];
  const frame=root.getBoundingClientRect();
  const scale=points[id].preview.width/full.width;
  const height=Math.min(root.clientHeight,full.height-root.scrollTop);
  return [id,{
   rect:{left:full.left,top:frame.top,width:full.width,height},
   crop:height*scale,offset:root.scrollTop*scale
  }];
 }));
}
function basePreviews(){
 const bounds=canvas.getBoundingClientRect();
 return new Map(points.map(point=>[
  point.index,
  {rect:{left:bounds.left+point.x-point.a/2,top:bounds.top+point.y-point.b/2,width:point.a,height:point.b},
   crop:point.preview.height,offset:0},
 ]));
}
function stopFocusMotion(){
 cancelAnimationFrame(motionFrame);
 movingPreviews=null;
 motionCanvas.hidden=true;
 graph.classList.remove('is-moving');
 scene.style.opacity='';
 queueGuide();
}
function movePreviews(from,to){
 const bounds=canvas.getBoundingClientRect();
 const ratio=Math.min(devicePixelRatio,2);
 motionCanvas.width=Math.round(innerWidth*ratio);
 motionCanvas.height=Math.round(innerHeight*ratio);
 motionInk.setTransform(ratio,0,0,ratio,0,0);
 motionCanvas.hidden=false;
 graph.classList.add('is-moving');
 function render(progress){
  const eased=(1-Math.cos(Math.PI*progress))/2;
  const interpolate=(a,b)=>a+(b-a)*eased;
  movingPreviews=new Map();
  motionInk.clearRect(0,0,innerWidth,innerHeight);
  motionInk.save();
  motionInk.beginPath();
  motionInk.rect(bounds.left,60,innerWidth-bounds.left,Math.max(0,innerHeight-60));
  motionInk.clip();
  for(const [id,end] of to){
   const previous=from.get(id);
   const rect={};
   for(const key of ['left','top','width','height'])rect[key]=interpolate(previous.rect[key],end.rect[key]);
   const crop=interpolate(previous.crop,end.crop);
   const offset=interpolate(previous.offset,end.offset);
   movingPreviews.set(id,{rect,crop,offset});
   const {preview}=points[id];
   motionInk.drawImage(preview,0,offset,preview.width,crop,rect.left,rect.top,rect.width,rect.height);
  }
  motionInk.restore();
  if(!graph.hidden)scene.style.opacity=String(Math.max(0,(progress-.55)/.45));
 }
 render(0);
 const start=performance.now();
 function frame(now){
  const progress=Math.min(1,(now-start)/720);
  if(progress===1){
   if(graph.hidden){
    render(1);
    movingPreviews=null;
    motionFrame=requestAnimationFrame(stopFocusMotion);
   }else stopFocusMotion();
   return;
  }
  render(progress);
  motionFrame=requestAnimationFrame(frame);
 }
 motionFrame=requestAnimationFrame(frame);
}
addEventListener('resize',stopFocusMotion);

function showGraph(point,from){
 queueGuide();
 stopFocusMotion();
 hideConnectionEffect();
 graph.classList.remove('is-zoomed','is-dragging');
 drag=null;
 graph.hidden=!point;
 document.body.classList.toggle('has-focus',!graph.hidden);
 if(graph.hidden){
  graphPoints.clear();
  if(from&&!stopped)movePreviews(from,basePreviews());
  return;
 }
 root.replaceChildren();
 root.setAttribute('aria-label',point.displayName);
 graphPreview(root,point,640,360,false);
 root.scrollTop=0;
 flow.replaceChildren();
 graph.scrollTop=0;
 orbitZoom=1;scene.style.width='';scene.style.minHeight='';graph.scrollLeft=0;
 syncGuideHeight();
 showOrbit(point,from);
 if(!stopped)movePreviews(from,graphPreviews());
 queueGraphPaint();
}

const reading=document.querySelector('#reading');
const readingHome=reading.previousElementSibling;
function siteHeading(name,url){
 const heading=add(reading,'h2','');
 if(!/^https?:/.test(url)){heading.textContent=name;return}
 const link=add(heading,'a',name);link.href=url;link.target='_blank';link.rel='noopener';
}
const key=document.querySelector('#category-key');
const counts=new Map();
for(const point of points)for(const tag of point.tags)counts.set(tag,(counts.get(tag)||0)+1);
for(const [tag,count] of counts){
 const item=document.createElement('span');
 item.textContent=tag+' '+count+'곳';
 item.dataset.category=tag;
 key.append(item);
}
const index=document.querySelector('#studio-index');
function markIndex(button,follow=false){
 for(const item of index.children)item.setAttribute('aria-pressed',String(item===button));
 if(follow&&button)index.scrollTo({top:button.offsetTop-index.clientHeight/2,behavior:stopped?'auto':'smooth'});
}
const overview=document.createElement('button');
overview.textContent='전체 비교';overview.onclick=()=>select(null);index.append(overview);
const indexButtons=new Map();
for(const [name,url] of __ROSTER__){
 const button=document.createElement('button');button.textContent=name;index.append(button);
 const point=points.find(p=>p.name===name||p.name===name.replace(/\s*\([^)]*\)$/,''));
 if(point)indexButtons.set(point,button);
 button.onclick=()=>{
  if(point){select(point);return}
  select(null,{returnMotion:false});markIndex(button);reading.hidden=false;
  siteHeading(name,url);
  const status=document.createElement('p');status.textContent=name==='프론트도어'?'웹사이트 제작 중 · 작업 목록 미공개':'홈페이지 화면 수집 전';reading.append(status);
 };
}
markIndex(overview);
function select(point,{returnMotion=true}={}){
 const next=point===pinned?null:point;
 const from=next||(!graph.hidden&&returnMotion)?
  movingPreviews||(graph.hidden?basePreviews():graphPreviews()):null;
 pinned=point===pinned?null:point;reading.replaceChildren();reading.hidden=!pinned;markIndex(indexButtons.get(pinned)||overview,!!pinned);
 for(const item of key.children)item.style.color=pinned?.tags.includes(item.dataset.category)?(colors[item.dataset.category]||'#fff'):'#aaa';
 if(!pinned){readingHome.after(reading);showGraph(null,from);return;}
 scene.append(reading);
 siteHeading(pinned.displayName,pinned.url);
 const chain=add(reading,'div');chain.className='analysis-chain';
 for(const [texts,palette,shape] of analysisStages(pinned)){
  if(!texts.length)continue;
  const group=add(chain,'div');
  group.style.setProperty('--stage-color',palette[texts[0]]||'#aaa');
  for(const text of texts)addChip(group,text,palette[text]||'#ccc',shape);
 }
 showGraph(pinned,from);
}

const tasteView=document.querySelector('#taste-view');
const tasteOpen=document.querySelector('#taste-open');
const tasteReset=document.querySelector('#taste-reset');
const tasteTags=document.querySelector('#taste-tags');
const tasteStatus=document.querySelector('#taste-status');
const tasteResultsSection=document.querySelector('#taste-results-section');
const tasteResults=document.querySelector('#taste-results');
const tasteStepCount=document.querySelector('#taste-step-count');
const tasteStepHeading=document.querySelector('#taste-step-heading');
const tastePrevious=document.querySelector('#taste-previous');
const tasteNext=document.querySelector('#taste-next');
const chosenTags=new Set();
const tagOptions=new Map();
const tasteGroups={category:'배치 유형',feature:'화면 특징'};
let tasteStep=0;
let tasteRevealed=false;
const tasteFeatureRules={
 '아카이브 링크':['정보 위계','현재 작업을 살펴보다가 이전 작업으로 넘어갈 수 있다.'],
 '여러 작품을 한눈에':['그리드와 정렬','여러 작품을 한 화면에서 빠르게 비교할 수 있다.'],
 '작품 유형·연도 필터':['분류와 정보 구조','관심 있는 유형이나 시기의 작업으로 범위를 좁힐 수 있다.'],
 '작품과 소개 병치':['근접성과 정보 위계','작품을 살펴보면서 스튜디오 소개를 함께 읽을 수 있다.'],
 '전면 이미지':['크기와 시각적 위계','화면을 채운 작품이 먼저 눈에 들어올 수 있다.'],
 '텍스트와 이미지 병치':['근접성과 정보 위계','이미지와 옆의 설명을 서로 참조하며 읽을 수 있다.']
};
const tasteSiteNotes={
 '일상의실천':{
  '좌우 분할':'작품 목록 옆에 스튜디오 소개가 놓여',
  '작품과 소개 병치':'작품 목록 옆에서 스튜디오 소개가 함께 보여',
  '작품 유형·연도 필터':'작품 목록에서 유형과 연도를 따로 고를 수 있어'
 },
 '신덕호':{
  '슬라이드':'큰 이미지가 같은 자리에서 한 장씩 바뀌어',
  '전면 이미지':'한 장면이 첫 화면 대부분을 차지해',
  '아카이브 링크':'현재 작품 화면에서 링크로 아카이브에 들어갈 수 있어'
 },
 '김규호':{'작품별 캡션':'각 이미지 가까이에 작업 정보가 붙어'},
 '양장점':{'좌우 분할':'제작 정보 열과 작품 이미지 열이 나란히 이어져'},
 '매뉴얼 그래픽스':{'이미지 위 작품명':'큰 이미지 위에 작품명이 놓여 각 작업의 시작을 알려줘'},
 '에프티티지(FTTG)':{'작품별 캡션':'세 이미지 아래 같은 위치에 제목·날짜·유형이 붙어'},
 '불도저':{'작품별 캡션':'작품마다 제목과 제작 정보가 이미지 가까이에 모여'},
 '리모트':{'작품 옆에 제작 정보':'왼쪽에 작품 이미지가, 오른쪽에 제작 역할과 크레딧이 놓여'},
 '프레임빌더스':{'같은 위치의 갤러리 반복':'왼쪽 설명을 두고 오른쪽 같은 자리에서 갤러리가 이어져'},
 '1-2-3-4-5':{'분류·매체 필터':'목록 위에서 분류와 매체를 따로 고를 수 있어'},
 '글리치 팩토리':{
  '목록 중심':'작품 유형·작품명·클라이언트·연도가 각각 같은 열에 맞춰져',
  '유형·작품·클라이언트·연도 열':'작품명 옆에서 클라이언트와 연도 정보를 일정한 위치에 찾을 수 있어'
 }
};
const pointTasteTags=points.map(point=>{
 const tags=new Set();
 for(const [texts,palette,shape] of analysisStages(point)){
  if(!Object.hasOwn(tasteGroups,shape))continue;
  for(const label of texts){
   if(['기타 배치','미디어 배치 미확인','분류 전'].includes(label)||label.includes('근거 부족')||label.startsWith('이미지 위치 '))continue;
   const id=shape+':'+label;
   if(tags.has(id))continue;
   if(!tagOptions.has(id))tagOptions.set(id,{label,shape,color:palette[label]||'#ccc',count:0});
   tagOptions.get(id).count++;
   tags.add(id);
  }
 }
 return tags;
});
const tasteSteps=Object.entries(tasteGroups).map(([shape,title])=>{
 const options=[...tagOptions].filter(([,tag])=>tag.shape===shape)
  .sort(([,a],[,b])=>b.count-a.count||a.label.localeCompare(b.label,'ko'));
 const group=add(tasteTags,'div');
 group.hidden=true;
 group.setAttribute('aria-labelledby','taste-step-heading');
 const chips=add(group,'div');chips.className='taste-chips';
 for(const [id,{label,color}] of options){
  const button=add(chips,'button',label);
  button.type='button';
  button.className='sentence-chip '+shape+'-chip';
  button.style.setProperty('--chip-color',color);
  button.setAttribute('aria-pressed','false');
  button.onclick=()=>{
   if(chosenTags.has(id))chosenTags.delete(id);
   else chosenTags.add(id);
   tasteRevealed=false;
   updateTasteResults();
  };
  tagOptions.get(id).button=button;
 }
 return {title,group,options};
});
function tasteObservation(point,label){
 const specific=tasteSiteNotes[point.name]?.[label];
 if(specific)return specific;
 const boxes=[...new Map(data[point.index][3].filter(([x,y,w,h,,kind])=>
  kind&&w>=24&&h>=24&&x>=0&&x<point.width).map(rect=>[
   rect.slice(0,4).map(Math.round).join(':'),rect
  ])).values()].sort((a,b)=>a[1]-b[1]||a[0]-b[0]);
 const rows=[];
 for(const box of boxes){
  const row=rows.at(-1);
  if(row&&box[1]-row[0][1]<=16)row.push(box);
  else rows.push([box]);
 }
 if(label==='같은 크기의 이미지 영역 반복'){
  const sizes=new Map();
  for(const [,,w,h] of boxes){
   const size=Math.round(w)+' × '+Math.round(h);
   sizes.set(size,(sizes.get(size)||0)+1);
  }
  const repeat=[...sizes].sort((a,b)=>b[1]-a[1])[0];
  if(repeat?.[1]>1)return repeat[0]+'px 이미지 칸을 '+repeat[1]+'곳에 배치해';
 }
 if(label==='격자 배치'||label==='여러 작품을 한눈에'){
  const columns=Math.max(0,...rows.map(row=>{
   let right=-Infinity,count=0;
   for(const [x,,w] of [...row].sort((a,b)=>a[0]-b[0])){
    if(x<right-2)continue;
    right=x+w;count++;
   }
   return count;
  }));
  if(columns>1)return '한 줄에 이미지 영역을 최대 '+columns+'개 나란히 놓아';
 }
 if(label==='세로 연속'&&rows.length>1)return '이미지 영역 '+rows.length+'줄을 위에서 아래로 이어서';
 if(label==='단일 이미지 영역'&&boxes.length){
  const [,,w,h]=boxes[0];
  return '수집 화면에서 '+Math.round(w)+' × '+Math.round(h)+'px 이미지 칸 한 곳이 눈에 들어와';
 }
 if(label==='화면 폭의 90% 이상을 쓰는 이미지'){
  const widest=Math.max(0,...boxes.map(box=>box[2]));
  if(widest>=point.width*.9)return '가장 넓은 이미지 칸이 화면 폭의 약 '+Math.min(100,Math.round(widest/point.width*100))+'%를 차지해';
 }
 return {
  '격자 배치':'이미지 상자들이 가로 기준선에 맞춰 놓여',
  '좌우 분할':'텍스트와 작품 이미지가 서로 다른 열에 놓여',
  '세로 연속':'이미지 사이의 간격을 두고 작품이 아래로 이어져',
  '슬라이드':'같은 위치에서 작품이 한 장씩 바뀌어',
  '단일 이미지 영역':'이미지 영역 하나가 화면에서 두드러져',
  '열 맞춤 배치':'높이가 다른 이미지의 폭이 같은 열에 맞춰져',
  '목록 중심':'작품 정보를 열마다 같은 자리에 놓아',
  '같은 크기의 이미지 영역 반복':'이미지 칸이 일정한 크기로 이어져',
  '같은 너비·다른 높이':'이미지마다 높이는 다르지만 왼쪽과 오른쪽 기준선이 맞아',
  '가로·세로 이미지 혼용':'넓은 이미지와 세로로 긴 이미지가 한 화면에 놓여',
  '작품별 캡션':'작품 이미지 가까이에 설명이 붙어',
  '작품 옆에 제작 정보':'이미지 옆에서 제작 정보를 확인할 수 있어',
  '이미지 위 작품명':'작품명과 이미지 영역이 같은 자리에 겹쳐 보여',
  '전면 이미지':'작품 이미지가 첫 화면 대부분을 차지해',
  '화면 폭의 90% 이상을 쓰는 이미지':'이미지 한 칸이 가로 폭 대부분을 채워',
  '여러 작품을 한눈에':'여러 작품의 이미지가 같은 화면에 모여',
  '텍스트와 이미지 병치':'작품과 관련 텍스트가 바로 옆에 놓여'
 }[label];
}
function addTasteExplanation(info,point,tags){
 const choices=tags.map(id=>tagOptions.get(id));
 const features=choices.filter(tag=>tag.shape==='feature');
 const categories=choices.filter(tag=>tag.shape==='category');
 const [feature]=features,[category]=categories;
 const match=feature||category;
 if(!match)return;
 const {label}=match;
 const recorded=point.analysis;
 const rule=traitRules.find(rule=>rule[0]===label);
 const categoryPrinciple=interpretations[label]?.[1]||
  {'목록 중심':'정렬과 정보 위계','열 맞춤 배치':'그리드와 정렬'}[label];
 const [principle,effect]=recorded?.[1]===label?[recorded[5],recorded[7]]:
  rule?[rule[1],rule[3]]:
  tasteFeatureRules[label]||[categoryPrinciple,categoryEffects[label]];
 if(!principle||!effect)return;
 const sentence=add(info,'span');sentence.className='taste-explanation';
 function inlineTags(list){
  list.forEach((tag,i)=>{
   if(i)sentence.append(' · ');
   addChip(sentence,tag.label,tag.color,tag.shape);
  });
 }
 if(categories.length){
  inlineTags(categories);
  sentence.append(features.length?'의 ':'에는 ');
 }
 if(features.length){
  inlineTags(features);
  sentence.append('에는 ');
 }
 addChip(sentence,principle,principleColor,'principle');
 const observation=tasteObservation(point,label);
 sentence.append(' 원리가 쓰여, '+(observation?observation+' ':'')+effect.replace(/[.!?]$/,'')+'.');
}
function updateTasteResults(){
 queueGuide();
 const step=tasteSteps[tasteStep];
 tasteStepCount.textContent=(tasteStep+1)+' / '+tasteSteps.length;
 tasteStepHeading.textContent=step.title;
 let candidates=points.map((point,i)=>({point,tags:pointTasteTags[i]}));
 for(const stage of tasteSteps){
  stage.group.hidden=stage!==step;
  for(const [id,{button}] of stage.options){
   button.disabled=!candidates.some(item=>item.tags.has(id));
   if(button.disabled)chosenTags.delete(id);
   button.setAttribute('aria-pressed',String(chosenTags.has(id)));
   if(button.disabled)button.title='앞서 선택한 태그와 함께 쓰인 사례가 없어요.';
   else button.removeAttribute('title');
  }
  const selected=stage.options.map(([id])=>id).filter(id=>chosenTags.has(id));
  if(selected.length)candidates=candidates.filter(item=>selected.some(id=>item.tags.has(id)));
 }
 tastePrevious.disabled=tasteStep===0;
 tasteNext.textContent=tasteStep===tasteSteps.length-1?'결과 보기':
  step.options.some(([id])=>chosenTags.has(id))?'다음':'건너뛰기';
 tasteNext.disabled=tasteStep===tasteSteps.length-1&&!chosenTags.size;
 tasteReset.disabled=!chosenTags.size;
 tasteResultsSection.hidden=!tasteRevealed||!chosenTags.size;
 tasteResults.replaceChildren();
 if(tasteResultsSection.hidden)return;
 const matches=candidates.map(({point,tags})=>({point,tags:[...chosenTags].filter(id=>tags.has(id))}))
  .sort((a,b)=>b.tags.length-a.tags.length||a.point.displayName.localeCompare(b.point.displayName,'ko'));
 tasteStatus.textContent='선택한 태그 '+chosenTags.size+'개 · 일치하는 스튜디오 '+matches.length+'곳';
 for(const {point,tags} of matches){
  const button=add(tasteResults,'button');
  button.type='button';button.className='taste-result';
  const preview=add(button,'span');preview.className='taste-preview';
  graphPreview(preview,point,320,180);
  const heading=add(button,'span');heading.className='taste-result-heading';
  add(heading,'strong',point.displayName);
  const score=add(heading,'small',Math.round(tags.length/chosenTags.size*100)+'% 부합');
  score.className='taste-score';
  score.title='선택한 태그 '+chosenTags.size+'개 중 '+tags.length+'개 일치';
  addTasteExplanation(button,point,tags);
  button.onclick=()=>{
   setTasteView(false);
   select(point);
   root.focus({preventScroll:true});
  };
 }
}
function setTasteView(open){
 if(open){
  select(null,{returnMotion:false});
  updateTasteResults();
 }
 tasteView.hidden=!open;
 document.body.classList.toggle('taste-active',open);
 tasteOpen.setAttribute('aria-pressed',String(open));
 tasteOpen.textContent=open?'관계도로 돌아가기':'취향으로 찾기';
 if(open)document.querySelector('#taste-heading').focus({preventScroll:true});
 else tasteOpen.focus({preventScroll:true});
 queueGuide();
}
tasteOpen.onclick=()=>setTasteView(tasteView.hidden);
function moveTasteStep(step){
 tasteStep=step;
 tasteRevealed=false;
 updateTasteResults();
 tasteStepHeading.focus();
}
tastePrevious.onclick=()=>moveTasteStep(tasteStep-1);
tasteNext.onclick=()=>{
 if(tasteStep<tasteSteps.length-1)moveTasteStep(tasteStep+1);
 else{
  tasteRevealed=true;
  updateTasteResults();
  document.querySelector('#taste-results-heading').focus();
 }
};
tasteReset.onclick=()=>{chosenTags.clear();moveTasteStep(0);};

canvas.onclick=e=>select(hit(e));
addEventListener('keydown',e=>{
 if(e.key!=='Escape')return;
 if(!tasteView.hidden)setTasteView(false);
 else select(null);
});
for(const [id,step] of [['plus',.12],['minus',-.12]]){
 document.getElementById(id).onclick=()=>{
  if(!graph.hidden){zoomOrbit(orbitZoom+Math.sign(step)*.25);return;}
  if(!linear){zoom=Math.max(.55,Math.min(1.35,zoom+step));return;}
  const first=track.scrollLeft/(w/columns);
  columns=Math.max(1,Math.min(14,columns-Math.sign(step)));
  resize();
  track.scrollLeft=first*w/columns;
 };
}
const arrange=document.querySelector('#arrange');
arrange.textContent='일렬 보기';
arrange.onclick=()=>{
 linear=!linear;layoutChanged=performance.now();
 arrange.textContent=linear?'원형 보기':'일렬 보기';
 arrange.setAttribute('aria-pressed',String(linear));
 select(null,{returnMotion:false});
 if(!linear)track.scrollLeft=0;
 resize();
};
const viewDock=document.querySelector('#view-dock');
const guideOutput=document.querySelector('#view-guide');
let guideFrame=0;
function queueGuide(){
 cancelAnimationFrame(guideFrame);
 guideFrame=requestAnimationFrame(updateGuide);
}
function guideState(){
 if(!tasteView.hidden){
  if(!tasteResultsSection.hidden)return ['taste-results','취향 찾기 결과','부합률은 고른 태그 중 일치한 비율이에요. 카드를 누르면 관계도를 볼 수 있어요.'];
  if(tasteStep===0)return ['taste-layout','배치 유형 고르기','마음에 드는 배치를 고르세요. 여러 태그를 고르거나 건너뛸 수 있어요.'];
  return ['taste-features','화면 특징 고르기','원하는 특징을 고른 뒤 ‘결과 보기’를 누르세요. 회색은 앞서 고른 배치와 함께 쓰인 사례가 없는 태그예요.'];
 }
 if(!graph.hidden){
  return orbitZoom>1?
   ['graph-zoom','관계도 확대','빈 공간을 잡아 이동하고, 선에 마우스를 올려 읽기 효과를 보세요.']:
   ['graph','관계도','중앙 카드는 스크롤해 읽고, 바깥에서는 휠이나 +로 확대하세요. 가까이 있고 큰 카드일수록 비슷한 사이트예요.'];
 }
 if(linear)return ['linear','일렬 보기','가로로 스크롤해 비교하세요. +와 −로 한 화면에 보이는 카드 수를 바꿀 수 있어요.'];
 return ['overview','전체 보기','미리보기나 스튜디오 이름을 눌러 관계도를 열어보세요. 태그로 찾으려면 ‘취향으로 찾기’를 누르세요.'];
}
function updateGuide(){
 const message=guideState()[2];
 if(guideOutput.textContent!==message)guideOutput.textContent=message;
 syncGuideHeight();
}
function syncGuideHeight(){
 const height=viewDock.offsetHeight+'px';
 if(document.body.style.getPropertyValue('--guide-height')!==height)document.body.style.setProperty('--guide-height',height);
}
new ResizeObserver(syncGuideHeight).observe(viewDock);
updateGuide();
requestAnimationFrame(draw);
</script>
</html>'''
(p/'space.html').write_text(html.replace('__ROSTER__',json.dumps([[r[1],r[4] or ('https://frontdoor.kr/' if r[0]=='G46-155' else '')] for r in roster],ensure_ascii=False)).replace('__DATA__',json.dumps(nodes,ensure_ascii=False).replace('</','<\\/')))
print(len(nodes))

redirect = '<!doctype html><html lang="ko"><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=space.html"><title>분석 공간</title><a href="space.html">분석 공간</a></html>'
for entry in ('index.html','experiment.html'):
    (p/entry).write_text(redirect)

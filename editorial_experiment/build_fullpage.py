import pathlib,json
p=pathlib.Path(__file__).parent
import runpy
runpy.run_path(str(p/'build.py'))
html=(p/'experiment.html').read_text()
full=[json.load(open(p/'fullpage'/f'{i}.json')) for i in range(1,16)]
extra=[json.loads(f.read_text()) for f in sorted((p/'fullpage').glob('G46-*.json'))]
full.extend(extra)
presentation_traits = [
    ['작품 유형·연도 필터', '작품과 소개 병치'],
    ['전면 이미지', '아카이브 링크'],
    ['작품별 캡션', '여러 작품을 한눈에'],
    ['작품 옆에 제작 정보', '텍스트와 이미지 병치'],
    ['전면 이미지', '이미지 위 작품명'],
]
# Classify measured page composition, independent of page averages.
def classify_layout(page):
    if 'layout_tags' in page:
        return page['layout_tags']
    boxes = {}
    for element in page['elements']:
        r = element['rect']
        if element.get('kind') not in ('img', 'css-background', 'video', 'canvas') or min(r['w'], r['h']) < 24:
            continue
        boxes[tuple(round(r[k]) for k in ('x','y','w','h'))] = r
    rows = []
    for r in sorted(boxes.values(), key=lambda r: r['y']):
        if rows and abs(r['y'] - rows[-1][0]['y']) <= 16:
            rows[-1].append(r)
        else:
            rows.append([r])
    tags = []
    if sum(any(a['x']+a['w'] <= b['x']+2 for a in row for b in row if a is not b) for row in rows) >= 2:
        tags.append('격자 배치')
    if len(rows) >= 2 and all(len(row)==1 for row in rows) and all(a[0]['y']+a[0]['h'] <= b[0]['y']+16 for a,b in zip(rows,rows[1:])):
        tags.append('세로 연속')
    if len(boxes)==1:
        tags.append('단일 이미지 영역')
    return tags or ['기타 배치' if boxes else '미디어 배치 미확인']

classified = [classify_layout(page) for page in full[5:]]
for page in full[5:]:
    if 'traits' in page:
        presentation_traits.append(page['traits'])
        continue
    media = [e['rect'] for e in page['elements']
             if e.get('kind') in ('img','css-background','video','canvas')
             and min(e['rect']['w'], e['rect']['h']) >= 24]
    traits = []
    if any(r['w'] >= 1152 for r in media):
        traits.append('화면 폭의 90% 이상을 쓰는 이미지')
    shapes = {(round(r['w']), round(r['h'])) for r in media}
    if len(media) > len(shapes):
        traits.append('같은 크기의 이미지 영역 반복')
    if any(r['w'] > r['h'] * 1.25 for r in media) and any(r['h'] > r['w'] * 1.25 for r in media):
        traits.append('가로·세로 이미지 혼용')
    if not traits:
        traits.append('이미지 위치 '+str(len({tuple(round(r[k]) for k in ('x','y')) for r in media}))+'곳 관찰' if media else '이미지 배치 근거 부족')
    presentation_traits.append(traits)
script='''
const full=__FULL__;
for(const name of ['공영그래픽스튜디오','나우 위 라이즈','디디비비엠엠','리프트오프','백색공간','베르크','사록','스팍스에디션','에이비티','김영선',...full.slice(15).map(d=>d.name)]) {
 const index=sites.length; sites.push({name});
 const button=document.createElement('button'); button.textContent=name;
 button.onclick=()=>{selected=index;render()}; button.dataset.studioIndex=index;
 nav.append(button);
}

const categories=[['격자 배치','좌우 분할'],['슬라이드'],['격자 배치'],['좌우 분할','세로 연속'],['세로 연속'],...__CATEGORIES__];
const categoriesOf=i=>categories[i]||['분류 전'];
const presentationTraits=__TRAITS__;
let activeCategory=null;
const shortRender=render;
render=function(){if(mode==='source'){content.className='';shortRender();return}content.replaceChildren();content.className=selected===-1?'longcompare':'';document.querySelectorAll('#nav button').forEach((b,i)=>b.setAttribute('aria-pressed',i===0?selected===-1:(sites[selected]?.name===b.textContent||b.textContent.startsWith(sites[selected]?.name+'('))));document.querySelectorAll('[data-mode]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.mode===mode));full.forEach((d,i)=>{if(selected!==-1&&selected!==i)return;if(selected===-1&&activeCategory&&!categoriesOf(i).includes(activeCategory))return;let card=document.createElement('section');card.className='card';card.dataset.studioIndex=i;let meta=document.createElement('div');meta.className='meta';meta.textContent=sites[i].name+' · '+Math.round(d.height).toLocaleString()+'px';const original=document.createElement('a');original.href=d.url;original.target='_blank';original.rel='noopener';original.textContent=sites[i].name;meta.replaceChildren(original);card.append(meta);let vp=document.createElement('div');vp.className='viewport';let sz=document.createElement('div');sz.className='sizer';let sheet=document.createElement('div');sheet.className='sheet'+(guide?' guide':'');sheet.style.height=d.height+'px';sheet.style.overflow='hidden';sz.append(sheet);vp.append(sz);card.append(vp);vp.style.cursor='pointer';vp.addEventListener('click',()=>original.click());content.append(card);let scale=actual?1:Math.min(1,vp.clientWidth/1280);sz.style.width=1280*scale+'px';sz.style.height=d.height*scale+'px';sheet.style.transform=`scale(${scale})`;let used=new Set(),mi=0,ti=0;let media=d.elements.filter(e=>e.kind);let imageY=0;const ordered=mode==='images'?[...d.elements].sort((a,b)=>a.rect.y-b.rect.y||a.rect.x-b.rect.x):d.elements;ordered.forEach(e=>{if(e.rect.x<0||e.rect.x>=1280)return;if(e.kind){if(mode==='text')return;let key=[e.rect.x,e.rect.y,e.rect.w,e.rect.h].map(x=>Math.round(x)).join(':');if(used.has(key))return;used.add(key);let repeats=media.filter(m=>[m.rect.x,m.rect.y,m.rect.w,m.rect.h].map(x=>Math.round(x)).join(':')===key).length;const rect=mode==='images'?{...e.rect,x:0,y:imageY}:e.rect;if(mode==='images')imageY+=rect.h+24;let b=box(rect,'image');b.style.background='#e8e8e8';b.style.border='0';b.title=e.kind+' · '+e.rect.w.toFixed(2)+' × '+e.rect.h.toFixed(2)+' px';sheet.append(b)}else if(e.text&&mode!=='images'){let b=box(e.rect,'text');b.style.overflow='hidden';b.style.background='transparent';for(let k of ['font-size','font-weight','line-height','letter-spacing','text-align'])b.style.setProperty(k,e.style[k]);b.style.whiteSpace='pre-wrap';b.textContent=e.text;b.title='원본 텍스트: '+e.text;sheet.append(b)}});if(mode==='images'){sheet.style.height=Math.max(1,imageY)+'px';sz.style.height=Math.max(1,imageY)*scale+'px'}const tags=document.createElement('div');
tags.className='site-tags';
for(const value of [...categoriesOf(i),...(presentationTraits[i]||[]),Math.round(d.height).toLocaleString()+'px','미디어 '+d.elements.filter(e=>e.kind).length+'개',i>=14?'텍스트 미측정':'텍스트 '+d.elements.filter(e=>!e.kind).length+'개']){
 const isCategory=categoriesOf(i).includes(value);
 const tag=document.createElement(isCategory?'button':'span');
 tag.textContent=value;tags.append(tag);
 if(isCategory){
  tag.type='button';
  tag.setAttribute('aria-pressed',String(activeCategory===value));
  tag.onclick=()=>{
   activeCategory=activeCategory===value?null:value;
   selected=-1;render();content.scrollLeft=0;
   [...content.querySelectorAll('.site-tags button')].find(b=>b.textContent===value)?.focus({preventScroll:true});
  };
 }
}
meta.after(tags)})};
for(const id of ['lang','prev','next','counter'])document.getElementById(id)?.remove(); document.querySelector('[data-mode=source]')?.remove(); document.querySelector('header')?.remove();
document.querySelector('.toolbar')?.remove();
window.onresize=render;render();
'''.replace('__TRAITS__',json.dumps(presentation_traits,ensure_ascii=False)).replace('__CATEGORIES__',json.dumps(classified,ensure_ascii=False)).replace('__FULL__',json.dumps(full,ensure_ascii=False).replace('</','<\\/'))
roster=json.loads((p/'roster.json').read_text())[1:]
directory=[[r[1],r[4]] for r in roster]
script += """
const roster=__ROSTER__;
const allButton=nav.firstElementChild;
nav.replaceChildren(allButton);
allButton.onclick=()=>{activeCategory=null;selected=-1;render();content.scrollLeft=0};
roster.forEach(([name,url])=>{
 const index=sites.findIndex(site=>site.name===name||name.startsWith(site.name+'('));
 const button=document.createElement('button');
 button.textContent=name;
 button.onclick=()=>{
  if(index>=0){selected=index;render();return}
  nav.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',String(b===button)));
  content.className='';
  content.textContent='홈페이지 화면 수집 전';
  const address=(url||'').match(/^https?:[^\\s]+/);
  if(address){const link=document.createElement('a');link.href=address[0];link.textContent='기록된 웹사이트';link.target='_blank';link.rel='noopener';content.append(' · ',link)}
 };
 button.dataset.studioIndex=index;
 nav.append(button);
});
function followCard(event){
 const card=event.target.closest('.card[data-studio-index]');
 if(!card||!content.contains(card))return;
 if(event.type==='pointerover'&&card.contains(event.relatedTarget))return;
 const button=nav.querySelector('[data-studio-index="'+card.dataset.studioIndex+'"]');
 if(!button)return;
 nav.querySelector('.is-previewed')?.classList.remove('is-previewed');
 button.classList.add('is-previewed');
 const narrow=matchMedia('(max-width:700px)').matches;
 const offset=narrow
  ?{left:nav.scrollLeft+button.getBoundingClientRect().left-nav.getBoundingClientRect().left-(nav.clientWidth-button.offsetWidth)/2}
  :{top:nav.scrollTop+button.getBoundingClientRect().top-nav.getBoundingClientRect().top-(nav.clientHeight-button.offsetHeight)/2};
 nav.scrollTo({...offset,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});
}
const zoomBar=document.createElement('div');
zoomBar.className='zoom-bar';
document.querySelector('main').prepend(zoomBar);
const spaceLink=document.createElement('a');spaceLink.href='space.html';spaceLink.textContent='분석 화면 공간';if(window.parent!==window&&new URLSearchParams(location.search).has('embedded')){
 const roundButton=document.createElement('button');
 roundButton.textContent='원형 보기';
 roundButton.className='round-view';
 roundButton.onclick=()=>window.parent.postMessage('show-round-view',location.origin);
 zoomBar.append(roundButton);
}else zoomBar.append(spaceLink);
let columns=7;
const controls=[];
for(const [symbol,label,delta] of [['+','한 화면에 더 적게 보기',-1],['−','한 화면에 더 많이 보기',1]]){
 const button=document.createElement('button');
 button.textContent=symbol;button.title=label;button.setAttribute('aria-label',label);
 button.onclick=()=>{
  columns=Math.max(1,Math.min(full.length,columns+delta));
  content.style.setProperty('--columns',columns);
  render();
  controls[0].disabled=columns===1;
  controls[1].disabled=columns===full.length;
 };
 controls.push(button);zoomBar.append(button);
}
content.addEventListener('pointerover',followCard);
content.addEventListener('click',followCard);
render();
""".replace('__ROSTER__',json.dumps(directory,ensure_ascii=False).replace('</','<\\/'))
html=html.replace('</script>',script+'</script>')
html=html.replace('</style>','.longcompare{display:grid;grid-template-columns:repeat(__COUNT__,calc((100% + 16px)/var(--columns,7) - 16px));gap:16px;align-items:start;overflow-x:auto;scroll-snap-type:x proximity}.longcompare .card{min-width:0;scroll-snap-align:start}.fullnote{font-size:14px;line-height:1.6;margin:0 0 22px}aside button,.meta,footer{font-weight:600}.site-tags{display:flex;flex-wrap:wrap;gap:4px;margin:0 0 10px;font-size:11px;line-height:1.35}.site-tags span,.site-tags button{font:inherit;border:0;padding:2px 5px;background:#e8e8e8;color:#000}.site-tags button:hover,.site-tags button[aria-pressed=true]{background:#000;color:#fff}.meta a{color:inherit;text-decoration:none}.longcompare .meta{font-size:14px}.longcompare .evidence{font-size:12px;padding:8px 0}.longcompare .viewport{overflow-x:auto}main{margin-bottom:100px}aside{top:0;max-height:100vh;overflow:auto}aside button{border:0;padding:3px 0;line-height:1.15;color:#e8e8e8;background:transparent;transition:color 150ms ease}aside button:hover,aside button:focus-visible,aside button[aria-pressed=true],aside button.is-previewed{color:#000;background:transparent;text-decoration:none}@media(prefers-reduced-motion:reduce){aside button{transition:none}}.zoom-bar a{color:inherit;margin-right:8px}.zoom-bar{align-items:center;display:flex;justify-content:flex-end;gap:8px;margin-bottom:14px}.zoom-bar button.round-view{width:auto;padding:0 8px}.zoom-bar button{width:24px;height:24px;padding:0;font-size:14px;line-height:1}.zoom-bar button:disabled{opacity:.35;cursor:default}</style>')
html=html.replace('2026.11.19 수집','2026.11.20 전체 수집').replace('편집 규칙 치환 실험 01','편집 규칙 치환 실험 02 · 홈페이지 전체')
html=html.replace('같은 내용, 다섯 편집 구조','15개 홈페이지의 편집 구조').replace('William Morris × Walter Crane / 편집 규칙 치환 실험 02 · 홈페이지 전체','텍스트와 이미지 영역 / 홈페이지 전체').replace('동일 원고','수집 구조')
html=html.replace('__COUNT__',str(len(full))).replace('15개 홈페이지',str(len(full))+'개 홈페이지')
(p/'experiment.html').write_text(html)
(p/'index.html').write_text(html)
from collections import Counter
print(len(full), Counter(tag for tags in classified for tag in tags))

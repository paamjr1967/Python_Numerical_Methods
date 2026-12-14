"use strict";
const $=id=>document.getElementById(id);
const make=(tag,cls='',text='')=>{const e=document.createElement(tag);e.className=cls;e.textContent=text;return e};
const button=(label,fn)=>{const b=make('button','',label);b.type='button';b.onclick=fn;return b};
const addOption=(el,value,label=value)=>el.add(new Option(label,value));
const rows=Object.entries(catalog.methods);
let key,readers={},last,worker,ready=false,busy=false,job=0,previewID=0,raw='',url='',timer,previewTarget;
const shortcut={'1.1c':'Calculator','2.3':'Matrix','3.3t':'Table','9.3f':'Root','4.1f':'Integral','21.1':'2D','21.2':'3D'};
for(const [id,label] of Object.entries(shortcut)){
 const b=button(label,()=>{$('find').value='';$('group').value=id.split('.')[0];fill(id)});b.dataset.key=id;$('quick').append(b);
}
catalog.chapters.forEach((name,i)=>addOption($('group'),i+1,(i+1)+' · '+name));
function fill(id){
 const query=$('find').value.toLowerCase().trim();$('method').replaceChildren();
 for(const [k,v] of rows){
   if(query?!(k+' '+v.name+' '+v.help).toLowerCase().includes(query):k.split('.')[0]!==$('group').value)continue;
   addOption($('method'),k,k+' · '+v.name);
 }
 if(id)$('method').value=id;
 if(!$('method').options.length){$('method').add(new Option('No match — change search',''));return}
 render($('method').value);
}
$('group').onchange=()=>{$('find').value='';fill()};
$('find').oninput=()=>fill();
$('method').onchange=()=>render($('method').value);
$('reset').onclick=()=>render(key);
function num(el,label){
 const s=el.value.trim().replace('−','-').replace(',','.');
 if(!/^[+-]?(?:\d+\.?\d*|\.\d+)(?:e[+-]?\d+)?$/i.test(s)||!Number.isFinite(Number(s))){
  el.classList.add('invalid');el.focus();throw Error('Check '+label+': enter a finite number.');
 }
 return Number(s);
}
function numeric(v,name){
 const e=make('input');e.inputMode='decimal';e.value=v;e.setAttribute('aria-label',name);e.autocomplete='off';e.className='numeric';
 e.onfocus=()=>{last=e;$('assist').hidden=false;document.body.classList.add('editing')};e.onblur=()=>{document.body.classList.remove('editing')};
 e.oninput=()=>e.classList.remove('invalid');
 e.onkeydown=ev=>{if(ev.key==='Enter'){ev.preventDefault();nextCell(e)}};
 return e;
}
function nextCell(e){
 const a=[...$('fields').querySelectorAll('.numeric')],i=a.indexOf(e);
 if(i+1<a.length){a[i+1].focus();a[i+1].select()}else e.blur();
}
for(const b of $('assist').children){
 b.onpointerdown=e=>e.preventDefault();
 b.onclick=()=>{
  if(!last||!last.isConnected)return;
  let v=last.value,op=b.dataset.op;
  if(op==='next')return nextCell(last);
  if(op==='clear')last.value='';
  if(op==='exponent'&&v&&!/e/i.test(v))last.value=v+'e';
  if(op==='sign'){
   const pos=v.search(/e/i)+1,s=v.slice(pos);
   last.value=v.slice(0,pos)+(s.startsWith('-')?s.slice(1):'-'+s.replace(/^\+/,''));
  }
  last.focus();last.dispatchEvent(new Event('input',{bubbles:true}));
 }
}
function fromText(text){
 return text.trim().split(/[\r\n;]+/).filter(s=>s.trim()).map(s=>s.includes('\t')?s.split('\t'):s.trim().split(/[,\s]+/));
}
function sheet(el,name,initial){
 const isTable=name==='table',vector=!isTable&&!Array.isArray(initial[0]);
 let data=isTable?fromText(initial):vector?initial.map(t=>[t]):initial;
 const cols=data[0].length,sc=make('div','scroller'),bar=make('div','mini'),paste=make('textarea'),apply=button('Use pasted data',()=>replace(paste.value));
 paste.placeholder='Paste spreadsheet rows here';paste.hidden=apply.hidden=true;
 let cells=[];
 function replace(text){
  try{
   let d=fromText(text);
   if(vector)d=d.flat().map(v=>[v]);
   if(!d.length||d.some(r=>r.length!==d[0].length)||(isTable&&d[0].length!==cols))throw Error('Check the number of columns. Use tabs for decimal commas.');
   if(d.length*d[0].length>10000)throw Error('Use up to 10,000 cells on mobile.');
   data=d;draw();paste.hidden=apply.hidden=true;paste.value='';dirty();
  }catch(e){problem(e.message)}
 }
 function draw(){
   const t=make('table'),tr=t.insertRow();tr.append(make('th','','#'));
   data[0].forEach((v,j)=>tr.append(make('th','',isTable?'xyz'[j]:vector?name:String(j+1))));
   cells=data.map((row,i)=>{
    const tr=t.insertRow();tr.append(make('th','',String(i+1)));
    return row.map((val,j)=>{
     const label=name+' ['+(i+1)+', '+(j+1)+']',e=numeric(val,label);
     e.onpaste=ev=>{const s=ev.clipboardData.getData('text');if(/[\t;\n]/.test(s.trim())){ev.preventDefault();replace(s)}};
     tr.insertCell().append(e);return e;
    });
   });
   sc.replaceChildren(t);
 }
 function resize(r,c){
  data=cells.map(row=>row.map(e=>e.value));
  if(r>0)data.push(data[0].map(()=>''));
  if(r<0&&data.length>1)data.pop();
  for(const row of data){if(c>0)row.push('');if(c<0&&row.length>1)row.pop()}
  draw();dirty();
  if(r>0)cells.at(-1)[0].focus();if(c>0)cells[0].at(-1).focus();
 }
 bar.append(button('+ Row',()=>resize(1,0)),button('− Row',()=>resize(-1,0)));
 if(!vector&&!isTable)bar.append(button('+ Col',()=>resize(0,1)),button('− Col',()=>resize(0,-1)));
 bar.append(button('Paste',()=>{paste.hidden=apply.hidden=false;paste.focus()}));
 el.append(sc,bar,paste,apply);draw();
 return ()=>{
  const a=cells.map(row=>row.map(e=>num(e,e.getAttribute('aria-label'))));
  return vector?a.flat():a;
 };
}
function formulaPad(el,e){
 const pad=make('div','keys'),preview=make('img','preview');preview.alt='Equation preview';preview.hidden=true;
 const tokens=['sin','cos','tan','√','xⁿ','ln','exp','π','(',')','7','8','9','÷','⌫','4','5','6','×','x','1','2','3','−','y','0','.','±','+','AC'];
 function update(){
   clearTimeout(timer);preview.hidden=true;
   const id=++previewID;previewTarget=preview;
   timer=setTimeout(()=>{if(ready&&!busy&&e.isConnected&&e.value)worker.postMessage({type:'preview',formula:e.value.replace(/,/g,'.'),id})},330);
 }
 e.oninput=update;e.onfocus=()=>{$('assist').hidden=true;update()};
 tokens.forEach((label,i)=>{
  const b=button(label,()=>{
   let a=e.selectionStart,z=e.selectionEnd,selected=e.value.slice(a,z);
   let s=({'÷':'/','×':'*','−':'-','π':'pi','xⁿ':'^','√':'sqrt'}[label]||label);
   const wrap=['sin','cos','tan','sqrt','ln','exp'].includes(s);
   if(wrap)s+='('+selected+')';
   if(label==='AC'){a=0;z=e.value.length;s=''}
   if(label==='⌫'){if(a===z)a=Math.max(0,a-1);s=''}
   if(label==='±'){if(selected)s='-('+selected+')';else s='-'}
   if(label==='xⁿ'&&selected)s='('+selected+')^';
   e.setRangeText(s,a,z,'end');
   if(wrap&&!selected)e.setSelectionRange(a+s.length-1,a+s.length-1);
   e.dispatchEvent(new Event('input',{bubbles:true}));
  });
  b.onpointerdown=ev=>ev.preventDefault();if(i<10||i%5>2)b.className='fn';pad.append(b);
 });
 el.append(preview,pad);update();
}
function field(name,v){
 const el=make('div'),label=make('label','',name.replaceAll('_',' '));el.append(label);
 const id='field-'+name;label.htmlFor=id;
 if(name==='table'||(Array.isArray(v)&&v.length&&(typeof v[0]==='number'||Array.isArray(v[0])&&typeof v[0][0]==='number'))){
   el.className='wide';readers[name]=sheet(el,name,v);
 }else{
   let e;
   const options=catalog.methods[key].options[name];
   if(options||typeof v==='boolean'){
     e=make('select');for(const opt of options||['true','false'])addOption(e,opt);
     e.value=String(v);readers[name]=()=>typeof v==='boolean'?e.value==='true':e.value;
   }else if(typeof v==='number'){
     e=numeric(v,name);readers[name]=()=>num(e,name);
   }else{
     el.className='wide';const formula=['formula','model','derivative','kernel','real','imag'].includes(name)&&typeof v==='string';
     e=make(formula||typeof v==='object'?'textarea':'input',formula?'math':'');
     e.spellcheck=false;e.autocapitalize='off';e.autocomplete='off';
     e.value=typeof v==='string'?v:JSON.stringify(v);
     readers[name]=()=>typeof v==='string'?(formula?e.value.replace(/,/g,'.'):e.value):JSON.parse(e.value);
     if(formula){el.append(e);formulaPad(el,e)}
   }
   e.id=id;if(!e.parentNode)el.append(e);
 }
 $('fields').append(el);
}
function dirty(){
 if(busy){job++;busy=false;$('run').disabled=!ready;$('status').textContent='Inputs changed'}
 raw='';$('tools').hidden=$('plot').hidden=true;$('out').textContent='—';$('out').className='';
 if(url){URL.revokeObjectURL(url);url=''}
}
$('fields').addEventListener('input',dirty);
function render(k){
 key=k;job++;previewID++;last=null;dirty();$('assist').hidden=true;
 const m=catalog.methods[key];$('number').textContent=key;$('title').textContent=m.name;$('help').textContent=m.help;
 $('group').value=key.split('.')[0];
 for(const b of $('quick').children)b.classList.toggle('selected',b.dataset.key===key);
 $('fields').replaceChildren();readers={};
 for(const [name,value] of Object.entries(m.defaults))field(name,value);
 if(busy){start()}
}
function problem(msg){$('out').textContent=msg;$('out').className='error';$('notice').textContent=msg;$('tools').hidden=true}
function style(){return {style:$('style').value,places:Number($('places').value)}}
function run(){
 if(!ready||busy)return;
 try{
  const params=Object.fromEntries(Object.entries(readers).map(([name,get])=>[name,get()]));
  dirty();busy=true;$('run').disabled=true;$('status').textContent='Calculating…';$('notice').textContent='';$('restart').hidden=false;
  worker.postMessage({type:'run',id:++job,key,params,...style()});
 }catch(e){problem(e.message);if(!document.querySelector('.invalid'))$('result').scrollIntoView({block:'nearest'})}
}
$('run').onclick=run;
function changeStyle(){
 $('places').disabled=$('style').value==='standard';
 if(raw)worker.postMessage({type:'format',raw,id:++job,...style()});
}
$('style').onchange=$('places').onchange=changeStyle;
for(let n=0;n<=15;n++)addOption($('places'),n);
$('places').value='4';changeStyle();
$('copy').onclick=async()=>{try{await navigator.clipboard.writeText($('out').textContent);$('status').textContent='Copied'}catch{$('notice').textContent='Select and hold the result to copy it.'}};
function start(){
 if(worker)worker.terminate();
 ready=busy=false;$('restart').hidden=true;$('run').disabled=true;$('status').textContent='Loading Python…';
 worker=new Worker('engine.js?v=110b',{type:'module'});
 function fail(msg){$('restart').hidden=false;$('status').textContent='Connection error';$('notice').textContent='Reconnect and restart. '+msg}
 worker.onerror=ev=>fail(ev.message);
 worker.onmessage=({data:m})=>{
  if(m.type==='fail')return fail(m.text);
  if(m.type==='phase'){$('status').textContent=m.text;return}
  if(m.type==='ready'){
   ready=true;$('run').disabled=false;$('status').textContent='Ready';
   $('notice').textContent='Calculations stay on this device. Save exports full precision.';
   const e=document.querySelector('.math');if(e)e.oninput();return;
  }
  if(m.type==='preview'){
   if(m.id===previewID&&m.image){previewTarget.src=m.image;previewTarget.hidden=false}return;
  }
  if(m.id!==job)return;
  busy=false;$('run').disabled=false;$('restart').hidden=true;$('status').textContent='Ready';
  if(m.error)problem(m.error);
  else{
   $('tools').hidden=false;$('copy').hidden=!!m.image;
   $('plot').hidden=!m.image;$('out').textContent=m.text||'';
   $('out').className=m.text&&m.text.length<24?'simple':'';
   if(m.image){$('plot').src=m.image;$('save').href=m.image}
   else{raw=m.raw;if(url)URL.revokeObjectURL(url);url=URL.createObjectURL(new Blob([raw],{type:'application/json'}));$('save').href=url}
   $('save').download='PNM-'+key+(m.image?'.png':'.json');
   $('notice').textContent=m.image?'Save as PNG or hold the image to share it.':'Copy uses the display format. Save keeps full precision.';
  }
  if(m.type==='run'&&window.innerWidth<=740)$('result').scrollIntoView({block:'start',behavior:'smooth'});
 };
}
$('restart').onclick=start;fill('1.1c');start();



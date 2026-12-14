// A separate worker keeps the controls responsive while Python runs.
const base='https://cdn.jsdelivr.net/pyodide/v314.0.8/full/';
let py;
async function boot(){
  const files=['pnm','inputs','variants','equations','display'];
  const sources=Promise.all(files.map(async name=>{
    const r=await fetch(name+'.py',{cache:'no-cache'});
    if(!r.ok)throw Error('Missing '+name+'.py');
    return [name+'.py',await r.text()];
  }));
  importScripts(base+'pyodide.js');
  py=await loadPyodide({indexURL:base});
  postMessage({type:'phase',text:'Loading libraries…'});
  await py.loadPackage(['numpy','scipy','pywavelets','matplotlib','pycryptodome']);
  for(const [name,text] of await sources)py.FS.writeFile(name,text);
  postMessage({type:'phase',text:'Starting Python…'});
  await py.runPythonAsync(`
import matplotlib
matplotlib.use('Agg')
import pnm, json, io, base64
from equations import typeset
from display import present
def image_url(fig):
    out=io.BytesIO()
    try:
        fig.savefig(out,format="png",dpi=145,bbox_inches="tight",pad_inches=.08)
        return "data:image/png;base64,"+base64.b64encode(out.getvalue()).decode()
    finally:
        pnm.plt.close(fig)
def process(text):
    m=json.loads(text)
    if m["type"]=="preview":
        label=typeset(m["formula"])
        fig=pnm.plt.figure(figsize=(.01,.01))
        fig.text(0,0,label,fontsize=16,color="#124957")
        return json.dumps(dict(image=image_url(fig)))
    if m["type"]=="format":v=m["raw"]
    else:v=pnm.run(m["key"],m["params"])
    if isinstance(v,str):
        return json.dumps(dict(raw=v,text=present(v,m["style"],m["places"])))
    return json.dumps(dict(image=image_url(v)))
`);
  postMessage({type:'ready'});
}
onmessage=({data:m})=>{
  try{
    py.globals.set('request_data',JSON.stringify(m));
    let result=JSON.parse(py.runPython('process(request_data)'));
    postMessage({...result,type:m.type,id:m.id});
  }catch(e){
    postMessage({type:m.type,id:m.id,error:e.message.trim().split('\n').pop()});
  }
};
boot().catch(e=>postMessage({type:'fail',text:e.message}));

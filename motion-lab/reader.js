let model
async function load(){
  importScripts('assets/ort.wasm.min.js')
  ort.env.wasm.numThreads=1
  ort.env.wasm.wasmPaths=new URL('assets/',location.href).href
  const bytes=new Uint8Array(203357712)
  const step=8388608
  for(let offset=0;offset<bytes.length;offset+=step){
    const path='assets/part-'+String(offset/step).padStart(2,'0')
    const response=await fetch(path)
    const part=new Uint8Array(await response.arrayBuffer())
    if(!response.ok||part.length!==Math.min(step,bytes.length-offset))throw Error('Model download interrupted. Check your connection and retry.')
    bytes.set(part,offset)
    postMessage({status:'Downloading model · '+Math.round(100*(offset+part.length)/bytes.length)+'%'})
  }
  postMessage({status:'Starting the speech model…'})
  model=await ort.InferenceSession.create(bytes,{executionProviders:['wasm']})
}
onmessage=async({data})=>{
  try{
    if(!model)await load()
    if(!data.frames){postMessage({ready:true});return}
    const video=new ort.Tensor('float32',data.input,[1,1,data.frames,88,88])
    const {log_probs}=await model.run({video})
    const values=log_probs.data
    postMessage({values},[values.buffer])
  }catch(e){postMessage({error:String(e.message||e).slice(0,160)})}
}

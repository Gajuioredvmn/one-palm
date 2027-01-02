// 驗證觸發的音效都有資料、沒有失真數值，並檢查分層音效有實際的時間差。
import fs from 'node:fs'
import os from 'node:os'
import {join} from 'node:path'
import {pathToFileURL} from 'node:url'
import assert from 'node:assert/strict'
const tmp=fs.mkdtempSync(join(os.tmpdir(),'one-palm-fx-'))
process.on('exit',()=>fs.rmSync(tmp,{force:true,recursive:true}))
fs.writeFileSync(join(tmp,'package.json'),'{"type":"module"}')
for(const file of ['m.js','sound.js','opt.js']){
  fs.copyFileSync(new URL('../js/'+file,import.meta.url),join(tmp,file))
}
const {Snd}=await import(pathToFileURL(join(tmp,'sound.js')))
const needed=new Set(['snapSteel','shard','tick','kick','weight','grit'])
for(const file of fs.readdirSync(new URL('../js/',import.meta.url))){
  if(!file.endsWith('.js'))continue
  const src=fs.readFileSync(new URL('../js/'+file,import.meta.url),'utf8')
  for(const [,key] of src.matchAll(/snd\.play\('([a-zA-Z0-9]+)'\s*[,)]/g))needed.add(key)
}
for(const sampleRate of [44100,48000]){
  const s=new Snd()
  s.c={sampleRate,createBuffer(n,length,rate){
    const channels=Array.from({length:n},()=>new Float32Array(length))
    return {numberOfChannels:n,sampleRate:rate,length,getChannelData:i=>channels[i]}
  }}
  s.build()
  const hits=[]
  s.play=(name,gain,opt={})=>{
    needed.add(name)
    hits.push([name,opt.at||0,gain])
  }
  for(let i=0;i<3;i++)s.entry(i)
  for(const zone of ['face','chest'])for(const lvl of [1,2,3])s.contact(zone,lvl)
  assert(hits.some(([k,t])=>k==='weight'&&t>0))
  assert(hits.every(([,t,g])=>t>=0&&g>0))
  for(const key of needed){
    const b=s.B[key]
    assert(b,key)
    const a=b.getChannelData(0)
    assert(a.every(Number.isFinite)&&a.some(x=>Math.abs(x)>.001),key)
  }
  console.log(sampleRate,needed.size,'effects OK')
}

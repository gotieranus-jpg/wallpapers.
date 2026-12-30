const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
class El {
 constructor(){this.children=[];this.attrs={};this.dataset={};this.events={};this.style={values:{},setProperty:(k,v)=>this.style.values[k]=v,removeProperty:k=>delete this.style.values[k]};this.className='';this.classList={toggle:(name,on)=>{let names=this.className.split(' ').filter(Boolean).filter(n=>n!==name);if(on)names.push(name);this.className=names.join(' ')}};this.textContent='';this.value=''}
 append(...xs){this.children.push(...xs)} replaceChildren(){this.children=[]}
 setAttribute(k,v){this.attrs[k]=v} addEventListener(k,v){this.events[k]=v}
 querySelector(s){return walk(this).find(n=>n.className.split(' ').includes(s.slice(1)))}
 getContext(){return new Proxy({},{get:()=>()=>{},set:()=>true})}
 click(){if(this.onclick)return this.onclick();return this.events.click?.()}
}
function walk(el){return [el,...el.children.flatMap(walk)]}
const ids={};['dash','status','motion','characterToggle','backgrounds','colors','mapCanvas','upload','reset','addBackground'].forEach(id=>ids[id]=new El())
const document={getElementById:id=>ids[id],createElement:()=>new El(),querySelectorAll:s=>Object.values(ids).flatMap(walk).filter(e=>e.className.split(' ').includes(s.slice(1)))};
const saved={};const localStorage={getItem:k=>saved[k],setItem:(k,v)=>saved[k]=v};
const URL={createObjectURL:()=> 'blob:test-image',revokeObjectURL:()=>{}};
class Image{set src(s){this.onload()}}
const context=vm.createContext({document,window:{},localStorage,console,URL,Image,crypto:{randomUUID:()=> 'test-123'},setTimeout,Date});
const root=path.join(__dirname,'..');vm.runInContext(fs.readFileSync(path.join(root,'app.js'),'utf8'),context);
(async()=>{for(let i=0;i<5;i++)await Promise.resolve();assert.equal(ids.backgrounds.children.length,5);assert.equal(ids.colors.children.length,5);ids.backgrounds.children[1].children[0].click();assert.ok(ids.dash.className.includes('preset-solar'));assert.equal(ids.dash.style.values['--a'],'#ff852c');ids.motion.click();assert.ok(ids.dash.className.includes('no-motion'));ids.characterToggle.click();assert.ok(ids.dash.className.includes('no-character'));await vm.runInContext("addImages([{name:'test.png',type:'image/png',size:1200}])",context);assert.equal(ids.backgrounds.children.length,6);assert.ok(ids.dash.className.includes('custom-bg'));assert.equal(ids.dash.style.values['--user-bg'],'url("blob:test-image")');await vm.runInContext("removeImage('user-test-123')",context);assert.equal(ids.backgrounds.children.length,5);ids.reset.click();assert.equal(ids.motion.attrs['aria-checked'],'true');assert.equal(ids.characterToggle.attrs['aria-checked'],'true');assert.ok(ids.dash.className.includes('preset-carbon'));assert.ok(!fs.existsSync(path.join(root,'mgu-repo.json')));assert.ok(fs.existsSync(path.join(root,'assets','goku.png')));console.log('PASS: presets, palettes, switches, local import/remove fallback and reset (simulated DOM). No browser visual or vehicle test.')})().catch(err=>{console.error(err);process.exitCode=1});

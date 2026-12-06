import { spawn } from "node:child_process";
import { mkdtemp, readFile, writeFile, rm } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";
const [browser, out, base] = process.argv.slice(2);
const profile = await mkdtemp(join(tmpdir(), "portfolio-browser-"));
const child = spawn(browser, ["--headless","--no-sandbox","--disable-dev-shm-usage","--disable-gpu","--remote-debugging-port=0","--user-data-dir="+profile,"about:blank"], {stdio:"ignore"});
const sleep = ms => new Promise(r => setTimeout(r,ms));
let socket;
try {
  let port;
  for (let i=0;i<100;i++) {
    try { port=Number((await readFile(join(profile,"DevToolsActivePort"),"utf8")).split("\n")[0]); if(port)break; } catch {}
    await sleep(100);
  }
  if(!port)throw Error("Chrome DevTools did not start");
  const response=await fetch("http://127.0.0.1:"+port+"/json/list");
  const target=(await response.json()).find(t=>t.type==="page");
  if(!target)throw Error("No browser page");
  socket=new WebSocket(target.webSocketDebuggerUrl);
  await new Promise((resolve,reject)=>{socket.addEventListener("open",resolve,{once:true});socket.addEventListener("error",reject,{once:true});});
  let id=0;
  const pending=new Map();
  socket.addEventListener("message",e=>{const m=JSON.parse(e.data);const p=pending.get(m.id);if(p){pending.delete(m.id);clearTimeout(p.timer);m.error?p.reject(Error(JSON.stringify(m.error))):p.resolve(m.result);}});
  const cdp=(method,params={})=>new Promise((resolve,reject)=>{const n=++id;const timer=setTimeout(()=>{pending.delete(n);reject(Error("Timeout: "+method));},30000);pending.set(n,{resolve,reject,timer});socket.send(JSON.stringify({id:n,method,params}));});
  await cdp("Page.enable");
  await cdp("Runtime.enable");
  const evaluate=async expression=>{const r=await cdp("Runtime.evaluate",{expression,awaitPromise:true,returnByValue:true});if(r.exceptionDetails)throw Error(JSON.stringify(r.exceptionDetails));return r.result.value;};
  const reports=[];
  const data=JSON.parse(await readFile("data/portfolio_preview.json","utf8"));
  const slugs=["home","projects","overview",...data.entries.map(e=>e.slug)];
  const featured=new Set(["collatz-hard","typr","aevral"]);
  for (const [width,height] of [[1440,1000],[390,844]]) {
    await cdp("Emulation.setDeviceMetricsOverride",{width,height,deviceScaleFactor:1,mobile:false});
    for(const slug of slugs) {
      const route=slug==="home"?"/":slug==="projects"?"/projects/":slug==="overview"?"/portfolio-preview/":"/work/"+slug+"/";
      const nav=await cdp("Page.navigate",{url:base+route});
      if(nav.errorText)throw Error(nav.errorText);
      let ready=false;
      for(let i=0;i<100;i++){try{ready=await evaluate("location.pathname === "+JSON.stringify(route)+" && document.readyState === 'complete' && !!document.querySelector('.pf-preview')");}catch{}if(ready)break;await sleep(150);}
      if(!ready)throw Error("Page not ready: "+route);
      await evaluate("Promise.race([document.fonts.ready,new Promise(r=>setTimeout(r,3000))]).then(()=>true)");
      await evaluate("window.scrollTo(0,0)");
      const report=await evaluate("({width:innerWidth,height:innerHeight,scrollWidth:document.documentElement.scrollWidth,title:document.title,hasContent:!!document.querySelector('.pf-preview')})");
      reports.push({slug,requestedWidth:width,requestedHeight:height,...report});
      if(report.width!==width || report.height!==height || report.scrollWidth>width || !report.hasContent)throw Error(JSON.stringify(reports.at(-1)));
      console.log(width,slug,"exact viewport; no overflow");
      if(["home","projects","overview"].includes(slug) || featured.has(slug)) {
        const shot=await cdp("Page.captureScreenshot",{format:"png",captureBeyondViewport:false,fromSurface:true});
        await writeFile(join(out,slug+"-"+(width===390?"mobile":"desktop")+".png"),Buffer.from(shot.data,"base64"));
      }
    }
  }
  for (const [width,height] of [[1440,1000],[390,844]]) {
    await cdp("Emulation.setDeviceMetricsOverride",{width,height,deviceScaleFactor:1,mobile:false});
    await cdp("Page.navigate",{url:base+"/search/"});
    let ready=false;
    for(let i=0;i<100;i++){try{ready=await evaluate("location.pathname === '/search/' && document.querySelectorAll('#search-results li').length === "+data.entries.length);}catch{}if(ready)break;await sleep(150);}
    if(!ready)throw Error("Search catalog failed to load");
    const result=await evaluate("(()=>{const s=document.getElementById('search-sort');s.value='completion';s.dispatchEvent(new Event('change'));const first=document.querySelector('#search-results li').textContent;const d=document.getElementById('search-discipline');d.value='engineering';d.dispatchEvent(new Event('change'));const filtered=document.querySelectorAll('#search-results li').length;d.value='';d.dispatchEvent(new Event('change'));const q=document.getElementById('search-input');q.value='Typr';q.dispatchEvent(new Event('input'));return {first,filtered,count:document.querySelectorAll('#search-results li').length,text:document.querySelector('#search-results li')?.textContent,overflow:document.documentElement.scrollWidth>innerWidth}})()");
    if(!result.first.includes("100%")||result.filtered!==data.entries.filter(e=>e.category==="engineering").length||result.count!==1||!result.text.includes("90%")||result.overflow)throw Error(JSON.stringify(result));
    reports.push({slug:"search",requestedWidth:width,requestedHeight:height,...result});
    const shot=await cdp("Page.captureScreenshot",{format:"png",captureBeyondViewport:false,fromSurface:true});
    await writeFile(join(out,"search-"+(width===390?"mobile":"desktop")+".png"),Buffer.from(shot.data,"base64"));
  }
  await writeFile(join(out,"viewport-report.json"),JSON.stringify(reports,null,2)+"\n");
} finally {
  socket?.close();
  if(child.exitCode===null && child.signalCode===null){
    const exited=new Promise(resolve=>child.once("exit",resolve));
    child.kill();
    await Promise.race([exited,sleep(5000)]);
    if(child.exitCode===null && child.signalCode===null){child.kill("SIGKILL");await Promise.race([exited,sleep(2000)]);}
  }
  try {await rm(profile,{recursive:true,force:true,maxRetries:8,retryDelay:250});}
  catch(error){console.warn("Temporary browser profile cleanup deferred to ephemeral runner:",error.code||error.message);}
}


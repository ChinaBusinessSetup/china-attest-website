const fs=require('fs'),vm=require('vm'),assert=require('assert');
async function run(status){
 const listeners={},attrs={};const fields=Object.fromEntries(['name','email','service','message'].map(n=>[n,{value:n==='message'?'Test':n,addEventListener:(e,f)=>listeners[n+e]=f}]));
 const button={innerHTML:'Send Enquiry',disabled:false},result={hidden:true,dataset:{},removeAttribute:n=>delete result.dataset.error};
 const form={elements:fields,reportValidity:()=>true,querySelector:()=>button,addEventListener:(e,f)=>listeners[e]=f,setAttribute:(k,v)=>attrs[k]=v,removeAttribute:k=>delete attrs[k],action:'original-endpoint',reset:()=>Object.values(fields).forEach(f=>f.value='')};let called;
 const count={textContent:''};const document={querySelector:q=>({'#contact-inquiry':form,'#contact-count':count,'#contact-result':result}[q]),querySelectorAll:()=>[]};
 class Data{constructor(){this.values=Object.fromEntries(Object.entries(fields).map(([n,f])=>[n,f.value]))}get(n){return this.values[n]}}
 vm.runInNewContext(fs.readFileSync(require('path').join(__dirname,'../dist/contact.js'),'utf8'),{document,FormData:Data,AbortController,setTimeout,clearTimeout,fetch:async(url,options)=>{called={url,options};return{ok:status===200,status}}});
 listeners.messageinput();assert.equal(count.textContent,'4 / 2000');await listeners.submit({preventDefault(){}});assert.equal(called.options.method,'POST');assert.equal(button.disabled,false);assert.equal(result.hidden,false);assert(!attrs['aria-busy']);
 if(status===200){assert(result.textContent.includes('Thank you'));assert.equal(fields.message.value,'')}else{assert.equal(fields.message.value,'Test');assert.equal(result.dataset.error,'true');assert(result.textContent.includes(status===429?'Too many':'could not confirm'))}
}
(async()=>{for(const s of [200,429,500])await run(s);console.log('PASS: contact.js simulated success, rate-limit and server-error branches; POST payload, field preservation, reset and busy-state recovery. No external request sent.')})().catch(e=>{console.error(e);process.exit(1)});

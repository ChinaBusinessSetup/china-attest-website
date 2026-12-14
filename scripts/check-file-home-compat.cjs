const fs=require('fs'),path=require('path'),vm=require('vm'),assert=require('assert');
const root=path.join(__dirname,'..'),dist=path.join(root,'dist');
const full=fs.readFileSync(path.join(dist,'app.js'),'utf8');
const marker='/* End local-file Home/Logo compatibility. */';
assert(full.includes(marker));const code=full.slice(0,full.indexOf(marker)+marker.length);
function check(protocol,source){
 const make=(text,brand,img,href='/')=>({textContent:text,href,classList:{contains:n=>brand&&n==='brand'},querySelector:n=>img&&n==='img'?{}:null,setAttribute(n,v){assert.equal(n,'href');this.href=v}});
 const links=[make('Home',false,false),make(' Home ',false,false),make('',true,true),make('',true,true),make('Services',false,false),make('Other',false,false)];
 const doc={currentScript:{getAttribute:n=>source},querySelectorAll:s=>{assert.equal(s,'a[href="/"]');return links}};
 vm.runInNewContext(code,{window:{location:{protocol}},document:doc});
 const expected=protocol==='file:'?source.split(/[?#]/)[0].replace(/[^/]*$/,'index.html'):'/';
 for(let i=0;i<4;i++)assert.equal(links[i].href,expected);
 for(let i=4;i<links.length;i++)assert.equal(links[i].href,'/');
}
const pages=fs.readdirSync(dist).filter(n=>n.endsWith('.html')&&fs.readFileSync(path.join(dist,n),'utf8').includes('src="app.js'));
assert.equal(pages.length,93);
for(const page of pages)for(const protocol of ['file:','http:','https:'])check(protocol,'app.js?v=current');
check('file:','../app.js?v=current');check('file:','../../app.js#test');
vm.runInNewContext(code,{window:{location:{protocol:'https:'}},document:{get currentScript(){throw new Error('HTTP must return before reading scripts')}}});
console.log(`PASS: ${pages.length} actual page entry points × file/http/https; nested relative script paths; only Home/brand Logo hrefs changed under file; HTTP returns without DOM access.`);

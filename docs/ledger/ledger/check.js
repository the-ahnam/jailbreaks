const fs=require('fs'),vm=require('vm'),assert=require('assert')
class Option{constructor(text,value){this.textContent=text;this.value=value}}
const dom={}
class Item{
 constructor(){this.children=[];this.value=''}
 add(x){this.children.push(x)}
 append(x){this.add(x)}
 replaceChildren(){this.children=[]}
 scrollIntoView(){}
 set id(val){dom[val]=this}
}
const ctx={document:{getElementById:k=>dom[k]??=new Item(),createElement:()=>new Item()},Option,window:{scrollTo(){}}}
vm.runInNewContext(fs.readFileSync('search.html','utf8').split('<script>')[1].split('</script>')[0],ctx)
let D=vm.runInNewContext('D',ctx)
assert.equal(dom.list.children.length,D.rows.length)
for(let x of D.rows){assert(fs.existsSync(dom[x.id].children[1].children[0].href));assert(x.topics.length)}
for(let q in D.topics){dom.topic.value=q;dom.topic.oninput();assert.equal(dom.list.children.length,D.topics[q].ids.length)}
for(let c of dom.chips.children)c.onclick()
dom.reset.onclick();dom.fix.checked=true;dom.fix.oninput()
assert.equal(dom.list.children.length,D.rows.filter(x=>x.change.ids.length).length)
dom.reset.onclick();dom.query.value='P58';dom.query.oninput();assert.equal(dom.list.children.length,1)
dom.P58.children[4].children[0].onclick();assert.equal(dom.query.value,'P59')
dom.reset.onclick();dom.query.value='承诺';dom.query.oninput();assert(dom.list.children.length>10)
console.log('OK',D.rows.length,'links,',Object.keys(D.topics).length,'topics, filters and revision jumps')

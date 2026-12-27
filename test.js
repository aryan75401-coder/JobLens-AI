// Headless logic checks with a minimal DOM substitute. Run with Node 18+.
const assert=require('node:assert/strict')
const html=require('node:fs').readFileSync(__dirname+'/index.html','utf8')
function element(){return {style:{},selectedIndex:0,children:[],append(x){this.children.push(x)},replaceChildren(){this.children=[]}}}
global.document={createElement:element}
for(let m of html.matchAll(/ id=(\w+)/g)) global[m[1]]=element()
eval(html.split('<script>')[1].split('</script>')[0]+ `
assert(c.every(([s],i)=>payment(s)===pred[i]))
assert.equal(out.children[0].textContent,'2 items to review')
sample(1);assert.match(out.children[0].textContent,/No warning/)
sample(2);assert.match(out.children[1].children[0].children[0],/Sensitive/)
reply.value='[0]';score();assert.match(statusText.textContent,/Enter/)
reply.value=JSON.stringify(pred);score();assert.deepEqual(report['Prompt A'], report['Context rules'])
version.selectedIndex=1;prepare();assert(promptBox.value.includes(p[1]))
console.log('All logic checks passed')
`)

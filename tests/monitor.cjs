const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const elements={};
function element(){return {append(v){this.value=v},replaceChildren(...cards){this.cards=cards}}}
const q=s=>elements[s]??=element();
q('input').value='2300';
const document={querySelector:q,createElement:element,documentElement:{}};
const source=fs.readFileSync('monitor.html','utf8').split('<script>')[1].split('</script>')[0];
vm.runInNewContext(source,{document,location:{protocol:'file:'},navigator:{language:'en'}});
assert.equal(q('main').cards[0].value.textContent,'50 %');
q('input').value='0';
q('input').oninput();
assert.equal(q('main').cards[0].value.textContent,'—');
q('#lang').onclick();
assert.equal(q('h1').textContent,'Odczyty szklarni');
for(const match of fs.readFileSync('index.html','utf8').matchAll(/<script>([\s\S]*?)<\/script>/g))new vm.Script(match[1]);
console.log('Monitor demo, sensor disconnect, language and panel syntax OK');

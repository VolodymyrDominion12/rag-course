import fs from 'node:fs';
const { JSDOM } = await import('jsdom');
const dom = new JSDOM('<!DOCTYPE html><body></body>', { pretendToBeVisual: true });
global.window = dom.window; global.document = dom.window.document;
try { Object.defineProperty(global, 'navigator', { value: dom.window.navigator, configurable: true }); } catch (e) {}
const mermaid = (await import('mermaid')).default;
const src = fs.readFileSync(process.argv[2], 'utf8');
const blocks = [];
const re = /```mermaid\n([\s\S]*?)```/g;
let m; while ((m = re.exec(src))) blocks.push(m[1]);
console.log('blocks:', blocks.length);
mermaid.initialize({ startOnLoad: false });
let ok = 0, fail = 0;
for (let i = 0; i < blocks.length; i++) {
  try { const d = await mermaid.parse(blocks[i]); console.log(`block ${i+1}: OK`, d && d.diagramType); ok++; }
  catch (e) { console.log(`block ${i+1}: FAIL ->`, String(e.message || e).split('\n').slice(0,8).join(' | ')); fail++; }
}
console.log('ok=', ok, 'fail=', fail);

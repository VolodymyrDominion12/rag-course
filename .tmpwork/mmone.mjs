import fs from 'node:fs';
const { JSDOM } = await import('jsdom');
const dom = new JSDOM('<!DOCTYPE html><body></body>', { pretendToBeVisual: true });
global.window = dom.window; global.document = dom.window.document;
try { Object.defineProperty(global, 'navigator', { value: dom.window.navigator, configurable: true }); } catch (e) {}
const mermaid = (await import('mermaid')).default;
mermaid.initialize({ startOnLoad: false });
const txt = fs.readFileSync(process.argv[2], 'utf8');
try { const d = await mermaid.parse(txt); console.log('OK', d.diagramType); }
catch (e) { console.log('FAIL ->', String(e.message||e).split('\n').slice(0,6).join(' | ')); }

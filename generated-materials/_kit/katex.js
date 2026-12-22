// stdin: JSON [[tex, display], ...]  ->  stdout: JSON [html, ...]
const katex = require('./vendor/katex/katex.min.js');
const items = JSON.parse(require('fs').readFileSync(0, 'utf8'));
const macros = { '\\dd': '\\mathrm{d}', '\\FT': '\\mathcal{F}', '\\e': '\\mathrm{e}', '\\i': '\\mathrm{i}' };
process.stdout.write(JSON.stringify(items.map(([t, d]) =>
  katex.renderToString(t, { displayMode: d, throwOnError: true, strict: false, output: 'html', macros }))));

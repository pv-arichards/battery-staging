// prototype: function lengths in a JS file using the acorn parser that ships inside node (needs --expose-internals)
const acorn = require('internal/deps/acorn/acorn/dist/acorn');
const walk = require('internal/deps/acorn/acorn-walk/dist/walk');
const fs = require('fs');
const [,, file, lim] = process.argv;
const src = fs.readFileSync(file, 'utf8');
let body = src, off = 0;
const ast = acorn.parse(body, { ecmaVersion: 'latest', locations: true, allowReturnOutsideFunction: true, allowAwaitOutsideFunction: true, sourceType: 'module' });
const rows = [];
walk.full(ast, (n) => {
  if (/^(FunctionDeclaration|FunctionExpression|ArrowFunctionExpression)$/.test(n.type)) {
    rows.push({ type: n.type, start: n.loc.start.line, end: n.loc.end.line, lines: n.loc.end.line - n.loc.start.line + 1 });
  }
});
rows.sort((a, b) => a.start - b.start);
const over = rows.filter((r) => r.lines > Number(lim));
console.log('functions:', rows.length, 'over', lim, ':', over.length);
over.forEach((r) => console.log(r.type, 'start=' + r.start, 'end=' + r.end, 'lines=' + r.lines));

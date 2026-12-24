// Runs every behaviour test in h/ and prints one line each. node h/all.js
const { execFileSync } = require('child_process');
const fs = require('fs'), path = require('path');
const here = __dirname;
const tests = fs.readdirSync(here).filter((f) => /^t\d+\.js$/.test(f)).sort((a, b) => (+a.slice(1)) - (+b.slice(1)));
let failed = 0;
for (const file of tests) {
  const began = Date.now();
  let out = '', ok = true;
  try { out = execFileSync('node', [path.join(here, file)], { encoding: 'utf8', timeout: 900000 }); }
  catch (e) { ok = false; out = String(e.stdout || '') + String(e.stderr || ''); }
  const last = out.trim().split('\n').pop() || '';
  const fails = (last.match(/fails (\d+)/) || [])[1];
  if (!ok || (fails && +fails > 0)) failed++;
  console.log((ok && (!fails || +fails === 0) ? 'ok  ' : 'FAIL') + ' ' + file.padEnd(8) + ((Date.now() - began) / 1000).toFixed(0).padStart(4) + 's  ' + last.slice(0, 90));
}
console.log(failed ? failed + ' of ' + tests.length + ' failed' : 'all ' + tests.length + ' passed');
process.exit(failed ? 1 : 0);

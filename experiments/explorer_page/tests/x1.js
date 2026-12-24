const load = require('./harness');
(async () => { const p = await load(); const w = p.w, idx = w.pgIndex(), ev = w.pgEvidenceIndex();
 const enc = {}; let codes = {}; 
 for (let e = 0; e < idx.src.length; e++) { const r = w.pgRelLabel ? w.pgRelLabel(idx.rel[e]) : idx.rel[e]; if (/encode/i.test(r)) { const k = idx.nodes[idx.src[e]].type + '>' + idx.nodes[idx.tgt[e]].type; enc[k] = (enc[k] || 0) + 1; } codes[r] = (codes[r] || 0) + 1; }
 console.log(enc, codes); const t = {}; for (const [i, l] of ev.byNode) { const k = idx.nodes[i].type + ':' + l[0].ptype; t[k] = (t[k] || 0) + 1; } console.log(t, idx.start && idx.start.length, Object.keys(idx), Object.keys(ev));
 for (const id of ['GENE:DRD2', 'PROTEIN:DRD2', 'GENE:SLC6A4', 'PROTEIN:SLC6A4']) { const i = idx.byId.get(id); console.log(id, i, (ev.byNode.get(i) || []).length, w.typeName); }
 console.log(w.pgSubsystemMembers(idx, 'drug:haloperidol').map((i) => idx.nodes[i].id), w.pgSubsystemMembers(idx, 'symptom:anhedonia').map((i) => idx.nodes[i].id));
 process.exit(); })();

"""Persist manual review of all assigned added math-font arguments."""
import json,csv,hashlib,datetime
from pathlib import Path
O=Path('/workspace/scratch/11746215f628/final_work');R=O/'reports';S=O.parent/'archive_work'
a=json.loads((R/'NOTATION_ARGUMENT_CANDIDATES.json').read_text())
dec={
 ('13_scan030',r'rational\,over\,'):('prose abbreviation expansion',r'rational\,over\,','The phrase is rat/k (or k-prime) after is; rules explicitly expand it to rational over k. The glossary specifically cites13_scan030 as an authorized use inside mathrm. Both k and the prime remain.'),
 ('13_scan034','fixes'):('prose predicate','fixes','The deleted alternative is g fixe: g is the grammatical subject and fixe is the French verb fixes. It does not name an exponent or object. The alternative gamma Tra remains exact.'),
 ('10_scan097',r'id.\,on\,Gr'):('prose indexing condition',r'id.\,on\,Gr','The condition on the automorphisms says identity on Gr. Only the ordinary preposition sur is translated to on; id., Gr, Aut and all other index symbols stay unchanged.'),
 ('10_scan103','nd'):('prose ordinal ending','nd','The phrase says the second side. French2 em/eme becomes English2 nd/nd; the numeral and alternatives remain. The superscript is an ordinal suffix, not an exponent of a mathematical quantity.'),
 ('10_scan135','the'):('prose article','the','The roman l is the elided definite article of l’image, not an independent mathematical variable. The translation the image retains the author’s underset M and all nearby symbols.'),
 ('12_scan005','forgetful'):('prose functor description','forgetful','In the pair consisting of the representation category and its forgetful functor, oubli is the ordinary descriptive name forgetful. No assigned symbol, index or object-label exponent is renamed; the malformed source parentheses remain.'),
 ('12_scan039','even'):('repaired object-label exponent','pair','M^{pair}(X) is a named graded part in the defining displayed formula. Restore exact pair rather than translating this symbolic object label to even.'),
 ('12_scan039','odd'):('repaired object-label exponent','impair','M^{impair}(X) is a named graded part in the defining displayed formula. Restore exact impair rather than translating this symbolic object label to odd.'),
 ('12_scan047','open'):('prose indexing condition','open','The limit index condition is U open, with dense on the next row. Ouvert is an ordinary predicate on U, not a symbol or a named category.'),
 ('12_scan047','of'):('prose preposition','of','Deleted de appears as a separate prose row between U open and dense. It is the ordinary preposition of; the nested deletion/uncertainty structure remains.'),
 ('12_scan048','open'):('prose indexing condition','open','The limit ranges over U open dense. Only the ordinary adjective ouvert becomes open; U and the cohomology formula remain exact.'),
 ('12_scan091','polynomial'):('prose indexing condition','polynomial','The sum condition says P a monic polynomial. French pol. is the word polynomial, not a renamed index. P, c_P, V_P and f_P stay unchanged.'),
 ('12_scan091','monic'):('prose indexing condition','monic','Unitaire qualifies the polynomial P in the sum condition and means monic. It is an ordinary mathematical adjective, not a name or index.')
}
rows=[]
for x in a:
 pg=x['page']
 if pg.split('_')[0] not in ('10','12','13'):continue
 key=pg,x['English argument'];kind,current,why=dec[key];n=x['English lines'][0]
 fp=S/'french'/pg.split('_')[0]/(pg+'.tex');ep=O/'english_new'/pg.split('_')[0]/(pg+'.tex');ff=fp.read_text().splitlines();ee=ep.read_text().splitlines()
 assert '\\'+x['command']+'{'+current+'}' in ee[n-1]
 rows.append({**x,'English argument now':current,'decision':kind,'reason':why,'English page sha256':hashlib.sha256(ep.read_bytes()).hexdigest(),'French context':'\n'.join(ff[max(0,n-3):n+2]),'English context':'\n'.join(ee[max(0,n-3):n+2])})
assert len(rows)==len(dec)==13
result={'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'parent_candidate_file_sha256':hashlib.sha256((R/'NOTATION_ARGUMENT_CANDIDATES.json').read_bytes()).hexdigest(),'scope':'All13 added math-font argument candidates in cotes10/12/13; exact local French and English context read.','counts':{'candidate_groups':len(rows),'repaired_object_label_groups':2,'accepted_prose_groups':11,'unresolved':0},'decisions':rows,'persistence':'12_scan039:16/21 repaired in raw English, persistent patches, TERMS_CHANGED and freeze. Source French unchanged. No other English change from this audit.'}
(R/'motives_NOTATION_ARGUMENT_DECISIONS.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
with (R/'motives_NOTATION_ARGUMENT_DECISIONS.tsv').open('w',newline='') as f:
 head=['page','command','English argument','English lines','count','French-only','English argument now','decision','reason','English page sha256'];w=csv.DictWriter(f,fieldnames=head,delimiter='\t',lineterminator='\n');w.writeheader()
 for x in rows:w.writerow({k:json.dumps(x[k],ensure_ascii=False) if isinstance(x[k],(list,dict)) else x[k] for k in head})
(R/'motives_NOTATION_ARGUMENT_DECISIONS.md').write_text('''# Added mathematical font arguments\n\nAll13 assigned candidate groups were read in French and English local context. Eleven are ordinary prose or explicitly authorized abbreviation expansions inside mathematical typography. Two require restoring object notation:12_scan039:16 `M^{pair}(X)` and:21 `M^{impair}(X)` had become even/odd in the baseline English. Both now preserve pair/impair exactly. The edits are logged, and the frozen report set was refreshed.\n\nThe other decisions distinguish a symbolic object name from a prose condition. The phrase identity **on** Gr, the adjectives **open** and **monic**, and the word **polynomial** specify conditions without renaming any index. The verb **g fixes** and article **the image** translate ordinary French prose. **Forgetful** describes the functor in the representation-category/forgetful-functor pair. **Rat/K** and the ordinal ending have their authorized English forms. Exact per-argument reasoning and paired contexts are in the JSON/TSV. No unresolved candidate remains.\n''')
print(result['counts'])

from pathlib import Path
import re, json, hashlib

ROOT = Path('/home/agent/work_SERIES_BOOK_V_C2')
HERE = Path(__file__).resolve().parent
UNITS = [
    '00_INTRODUCTION.tex',
    '01_STABILIZED_PAGES.tex',
    '04_FINITE_CONTROLLED_QUOTIENT.tex',
    '02_SMOOTH_STANDARD_TOTAL.tex',
    '03a_ACTUAL_PL_IDENTIFICATIONS.tex',
    '03_PL_STANDARD_TOTAL_AND_FIBRES.tex',
    '03b_ALL_PL_PROJECTION_CHARTS.tex',
    '05_PRESCRIBED_VALUES_AND_LOW_DIMENSIONS.tex',
    '05a_HIRSCH_COMPONENT_SUPPLEMENT.tex',
    '06_FERRY_COMPLETE_SELECTION.tex',
    '07_ADDITIONAL_V1_RESULTS.tex',
    '08_SOURCE_COMPARISONS.tex',
    '99_BIBLIOGRAPHY.tex',
]
body = '\n\n'.join('% ASSEMBLED UNIT: '+name+'\n'+(HERE/name).read_text()
                   for name in UNITS)
(HERE/'PUBLICATION_SINGULAR_ALL_DIMENSIONS.tex').write_text(body)

citation_map = {
    'SFMazur2025': 'BVsfMazur2025',
    'MilnorHCob': 'BVsfMilnor1965',
    'Hirsch1976': 'NCHirsch1976',
    'Whitehead1940': 'BVsfWhitehead1940',
    'SFFerry': 'BVsfFerry1978',
    'SFHusch1976': 'BVsfHusch1976',
    'SFHusch1978': 'BVsfHusch1978',
    'SFFunar': 'BVsfFunar2021',
    'SFKauffmanNeumann': 'BVsfKauffmanNeumann1977',
    'SFCacciatoriPigola': 'BVsfCacciatoriPigola2017',
    'SFPostedV1': 'BVsfPostedV12026',
    'SFHatcher': 'HatcherAT',
    'SFFarberSchutz': 'BVsfFarberSchutz2006',
    'SFFunarPinteaZhang': 'BVsfFunarPinteaZhang2010',
    'SFFerryGeometric': 'BVsfFerryGeometric',
    'SFGIMM': 'BVsfGIMM2026',
}
label_map = {
    'thm-fibre-product': 'bv:sf:singular-maps',
    'cor-fibre-multiple': 'bv:sf:singular-maps',
    'lem-fibre-pages': 'bv:sf:alln:pages',
    'sec:pages': 'bv:sf:alln:pages-section',
    'lem-fibre-control': 'bv:sf:alln:control',
    'sec:two-stratum': 'bv:sf:deployment-proof',
    'prop-low-dimensional-collapse': 'bv:sf:low-dimensional-collapse',
}
for label in re.findall(r'\\label\{([^}]+)\}', body):
    if label not in label_map:
        label_map[label] = 'bv:sf:alln:'+label.replace('sec:', '')
def transform(text):
    text = text.replace(r'\subsection', r'\subsubsection')
    text = text.replace(r'\section', r'\subsection')
    for old,new in citation_map.items():
        text = text.replace('{'+old+'}', '{'+new+'}')
    for old,new in label_map.items():
        text = text.replace('{'+old+'}', '{'+new+'}')
    return text

canonical_units = UNITS[1:10]
parts = [(HERE/'CANONICAL_02i_HEADER.tex').read_text()]
for name in canonical_units:
    unit=(HERE/name).read_text()
    if name == '05_PRESCRIBED_VALUES_AND_LOW_DIMENSIONS.tex':
        unit=unit.replace(
            r'and completes the proof of Theorem~\ref{thm-fibre-product} and'
            '\n'+r'Corollary~\ref{cor-fibre-multiple}.',
            r'and completes the proof of Theorem~\ref{thm-fibre-product}.')
    parts.append('% CANONICAL DERIVATIVE OF: '+name+'\n'+transform(unit))

unit7=(HERE/'07_ADDITIONAL_V1_RESULTS.tex').read_text()
control_start=unit7.index(r'\section{The two controls')
deploy_start=unit7.index(r'\section{Two-stratum source data}')
parts.append(transform(unit7[control_start:deploy_start]))

deploy_proof=unit7[deploy_start:]
end_heading=deploy_proof.index('\n\n')
heading=deploy_proof[:end_heading+2]
deploy_proof=deploy_proof[end_heading+2:]
# The heading included its label after the section command; retain it.
parts.append(transform(heading)+(HERE/'CANONICAL_DEPLOYMENT_STATEMENT.tex').read_text()
             +transform(deploy_proof)+r'''
For each endpoint component, the source is exactly the constructed
map \(f_*\), so its critical-point count is exactly the count in
Theorem~\ref{bv:sf:singular-maps}.  A source trivialization across
an exceptional value would identify its fibre with
\(S^n\amalg S^n\).  Restriction to connected components would
give \(Y_n\cong S^n\), contradicting the punctured-cone
fundamental-group calculation.  This verifies the asserted
failure of local triviality of the source as well.
\end{proof}
''')

retained = HERE/'CANONICAL_A7_RETAINED.tex'
if retained.exists():
    auxiliary = retained.read_text()
else:
    old = (ROOT/'run/TOME_V/chapters/02i_singular_fiber.tex').read_text()
    a=old.index(r'\begin{samepage}'+'\n'+r'\subsection*{A finite quotient')
    b=old.index(r'\subsection*{Completeness in the application', a)
    auxiliary=old[a:b]
    retained.write_text(auxiliary)
assert hashlib.sha256(auxiliary.encode()).hexdigest() == '9733189e512551c3ca0a12fd03fc3684ab35ac01caf8a8fb51173b1a139e7fe9'
parts.append('% Exact retained auxiliary proposition and proof.\n'+auxiliary)

comparison=(HERE/'08_SOURCE_COMPARISONS.tex').read_text()
comparison=comparison.replace(
    r'proper smooth criterion proved above supplies'
    '\n'+r'the bundle maps (A10).',
    r'proper smooth criterion in Section~\ref{bv:cm:proof:6-10}'
    '\n'+r'supplies its ordered-flow bundle maps and their reverse-flow inverses.')
parts.append(transform(comparison))
canonical='\n\n'.join(parts)
(HERE/'02i_SINGULAR_FIBER_ALL_DIMENSIONS_STAGED.tex').write_text(canonical)
manifest={
    'publication': {
       'file':'PUBLICATION_SINGULAR_ALL_DIMENSIONS.tex',
       'sha256':hashlib.sha256(body.encode()).hexdigest(),
       'bytes':len(body.encode()),'lines':len(body.splitlines())},
    'canonical_derivative': {
       'file':'02i_SINGULAR_FIBER_ALL_DIMENSIONS_STAGED.tex',
       'sha256':hashlib.sha256(canonical.encode()).hexdigest(),
       'bytes':len(canonical.encode()),'lines':len(canonical.splitlines()),
       'canonical_mutation':False,
       'retained_A7_sha256':hashlib.sha256(auxiliary.encode()).hexdigest()},
    'inputs':[
       {'file':name,'sha256':hashlib.sha256((HERE/name).read_bytes()).hexdigest()}
       for name in UNITS],
    'bibliography':'99_BIBLIOGRAPHY.tex',
    'citation_mapping_for_canonical':citation_map,
    'label_mapping_for_canonical':label_map,
    'omitted_from_canonical_only':{
       'Cannon':'bv:cm:suspension-factor and bv:cm:nonmanifold-fibres',
       'regularity':'bv:cm:regular-sources and proof sections6-2,6-7--6-10'},
}
(HERE/'ASSEMBLY_MANIFEST.json').write_text(json.dumps(manifest,indent=2))
print(json.dumps({key:manifest[key] for key in ['publication','canonical_derivative']},
                 indent=2))


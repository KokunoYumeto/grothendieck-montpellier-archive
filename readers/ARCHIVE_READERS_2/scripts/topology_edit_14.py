from topology_edit import addpatches,D
import json
p=D/'topology_patches.json';d=json.loads(p.read_text());d['156-4_scan025:11']=[[a.replace("\\'","'"),b.replace("\\'","'")]for a,b in d['156-4_scan025:11']];p.write_text(json.dumps(d,ensure_ascii=False,indent=1))
addpatches({
'156-4_scan026:6':[['The set.','The set'],[r'\uline{strata} (\uline{closed})',r'(\uline{closed}) \uline{strata}']],
'156-4_scan027:2':[[r'the set.}',r'the set}'],[r'\deleted{\unsure{let}}are',r'\deleted{\unsure{let}}let']],
'156-4_scan027:6':[[r'stratum \uline{open}',r'\uline{open} stratum']],
'156-4_scan027:12':[[r'\deleted{pt}',r'\deleted{point}'],[r'we \unsure{a}',r'we \unsure{have}'],[r'\uline{str. \unsure{f|l}}',r'\uline{\unsure{closed|l} stratum}']],
'156-4_scan027:27':[[r'\uline{Subsets} \uline{subsets}',r'\uline{Saturated} \uline{subsets}']],
'156-4_scan027:29':[['$F,G$ two','$F,G$ be two'],[r'\unsure{conditions|completions} equivalent',r'equivalent \unsure{conditions|completions}'],[r'\unsure{pr|by|for}',r'\unsure{for|by|for}'],['and the relation.','and the relation']],
'156-4_scan028:2':[[r'a subset \unsure{closed|closed.}',r'a \unsure{closed|closed} subset']],
'156-4_scan028:9':[[r'are $\unsure',r'are not $\unsure']],
'156-4_scan028:11':[["for $F'$ subfigure", "for $F'$ a subfigure"]],
'156-4_scan028:13':[[r'\unsure{relation}',r'\unsure{of equivalence}'],[r'sets\textsuperscript{t}.','set-theoretically']],
'156-4_scan029:7':[[r'sets\textsuperscript{t}','set-theoretically']],
'156-4_scan029:11':[[r'\unsure{a|--}',r'\unsure{have|--}']],
'156-4_scan029:13':[['multistrata.','multistrata']],
'156-4_scan029:15':[[r'\unsure{fer}',r'\unsure{clo}']],
'156-4_scan029:20':[['$H$ let','$H$ to be'],['compatible.}','compatible}'],['} to $F$','} with $F$']],
'156-4_scan029:28':[[r"the\unsure{\deleted{sets.}|sets.} \deleted{\unsure{su}} sum \unsure{amalgamated|amalgamated}",r"the \unsure{\deleted{set}|set} \deleted{\unsure{sum}} \unsure{amalgamated|amalgamated} sum"]],
'156-4_scan029:31':[['are so ss.','are so iff'],[r'\unsure{some|of}',r'\unsure{of the|of}']],
'156-4_scan029:33':[['set-theoretic-|set-theoretic-','set-theoretic|set-theoretic']],
'156-4_scan029:35':[[r'set-theoretically.\textsuperscript{t}','set-theoretically']],
'156-4_scan030:9':[['Equivalent.','Equivalent']],
'156-4_scan030:11':[[r'family \deleted{\unsure{finite}}',r'\deleted{\unsure{finite}} family']],
})

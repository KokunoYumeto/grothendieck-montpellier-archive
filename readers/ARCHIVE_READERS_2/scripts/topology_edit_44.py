from topology_edit import addlines,addpatches
addpatches({
'148_scan033:70':[['programme','program']],
'148_scan033:91':[['Éli.','Elim.']],
'148_scan034:3':[[r'general\textsuperscript{ly}','generally']],
'148_scan035:15':[[r'poin\textsuperscript{ts}','points']],
'148_scan036:4':[[r'essentiall\textsuperscript{y}','essentially']],
})
addlines(r'''
148_scan036:21	\deleted{equipped with} \inserted{\unsure{admitting}} an \unsure{antiautomorphism|anti-isomorphism}
148_scan036:22	\deleted{\(\unsure{\sigma}\)} involutive (``conjugation''), they are well known and of
148_scan036:23	\uline{real} moduli dimension \(1\), moreover the choice of a
148_scan036:24	further real point \(P\) gives one dimension
''')

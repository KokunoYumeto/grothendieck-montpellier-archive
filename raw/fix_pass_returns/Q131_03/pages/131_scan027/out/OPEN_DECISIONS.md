none

P07. The comparative span contains only isom, while the preceding word is common to both readings. The wider close-up shows just un isom. I placed isom in P07 and the independent est-to-un change in extra.tsv.
P23 and P34. Under the long cancellations some word divisions survive but not every letter. The uncertain readings stay inside the deletions and the raised replacement at P34 is transcribed separately.
P36. No preposition appears after réduit or before F on the next line. I kept the displayed equation and flagged the omitted link.

P07, exact-match fallback. The page tool strips spaces from extra.tsv before searching, so it matched est three times, including twice inside C'est. The literal before field, space-est-space, occurs once and touches neither adjacent decision. For this application I ran the packet's apply.py in memory with its before and after fields kept verbatim (vals[1], vals[2] instead of their stripped versions). All the original uniqueness, overlap, brace, choice and output checks ran. The source file stays available as shipped.
The common TSV reader also strips individual fields. For that one extra row I therefore read its raw UTF-8 fields with csv.DictReader and passed them to the same exact-match loop before applying the untrimmed values.

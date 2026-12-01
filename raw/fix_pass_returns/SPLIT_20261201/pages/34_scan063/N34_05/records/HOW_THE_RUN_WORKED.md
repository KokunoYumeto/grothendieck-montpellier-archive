# How the run worked: N34_05_34_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_05_34_063

Page: cote 34, scan 63. Written by tools/done.py from out/progress.log, 2026-12-01 18:11:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:43:35 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=7
2026-12-01 17:44:21 UTC  CROP  P15 P15_c01.jpg scan_box=1171,1149,1320,1250 size=700x474
2026-12-01 17:44:22 UTC  CROP  P19 P19_c01.jpg scan_box=1110,1278,1618,1368 size=700x124
2026-12-01 17:44:23 UTC  CROP  P25 P25_c01.jpg scan_box=1249,1677,1658,1807 size=700x222
2026-12-01 17:44:24 UTC  CROP  P28 P28_c01.jpg scan_box=274,1898,419,1982 size=700x406
2026-12-01 17:44:25 UTC  CROP  P28 P28_c02.jpg scan_box=370,1893,559,1977 size=700x311
2026-12-01 17:44:25 UTC  CROP  P31 P31_c01.jpg scan_box=859,1917,985,1997 size=700x444
2026-12-01 17:44:25 UTC  CROP  P34 P34_c01.jpg scan_box=1233,1984,1510,2077 size=700x235
2026-12-01 17:44:26 UTC  CROP  P35 P35_c01.jpg scan_box=478,2080,611,2129 size=700x258
2026-12-01 17:45:11 UTC  CROP  P15 P15_c02.jpg scan_box=362,1520,454,1601 size=700x616 on=G02
2026-12-01 17:45:33 UTC  READINGS  places=7 letters=13 seen_sha256=c30e79f563e108e386d8575a2363fec98ad6268addbf356a86bc37fe70547e44
2026-12-01 17:46:41 UTC  APPLY  places=7 changed=2 page_sha256=69a936a076aa0b886a8e62336682843068d6cd190f696dd8358e037a525b1531 answers_sha256=bef301bf889c95286ae15a98f300727dcf2b7fc9a45514391d4c4a77bf2ab262 unknown_commands=0
2026-12-01 17:46:41 UTC  DONE  all conditions hold
2026-12-01 18:11:06 UTC  DONE  all conditions hold
```

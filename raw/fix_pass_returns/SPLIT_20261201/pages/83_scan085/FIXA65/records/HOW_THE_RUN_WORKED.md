# How the run worked: FIXA65_83_085

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA65_83_085

Page: cote 83, scan 85. Written by tools/done.py from out/progress.log, 2026-12-01 15:38:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:26:04 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=9
2026-12-01 15:26:30 UTC  CROP  P02 P02_c01.jpg scan_box=1111,282,1385,412 size=700x332 on=G01
2026-12-01 15:26:30 UTC  CROP  P03 P03_c01.jpg scan_box=1474,295,1662,430 size=700x503 on=G01
2026-12-01 15:26:30 UTC  CROP  P04 P04_c01.jpg scan_box=426,383,621,472 size=700x319 on=G01
2026-12-01 15:26:30 UTC  CROP  P05 P05_c01.jpg scan_box=1196,582,1418,682 size=700x315 on=G02
2026-12-01 15:26:30 UTC  CROP  P05 P05_c02.jpg scan_box=602,613,1000,718 size=700x185 on=G02
2026-12-01 15:26:30 UTC  CROP  P06 P06_c01.jpg scan_box=241,770,332,842 size=700x554 on=G02
2026-12-01 15:26:30 UTC  CROP  P07 P07_c01.jpg scan_box=634,790,718,889 size=594x700 on=G02
2026-12-01 15:26:30 UTC  CROP  P07 P07_c02.jpg scan_box=889,856,1312,968 size=700x185 on=G02
2026-12-01 15:26:30 UTC  CROP  P07 P07_c03.jpg scan_box=1343,793,1668,895 size=700x220 on=G02
2026-12-01 15:26:30 UTC  CROP  P15 P15_c01.jpg scan_box=567,2008,795,2105 size=700x298 on=G03
2026-12-01 15:26:30 UTC  CROP  P15 P15_c02.jpg scan_box=1102,1993,1475,2091 size=700x184 on=G03
2026-12-01 15:26:30 UTC  CROP  P16 P16_c01.jpg scan_box=467,2096,765,2189 size=700x218 on=G03
2026-12-01 15:26:30 UTC  CROP  P18 P18_c01.jpg scan_box=603,2166,1061,2260 size=700x144 on=G03
2026-12-01 15:26:31 UTC  CROP  P18 P18_c02.jpg scan_box=787,2242,1345,2338 size=700x120 on=G03
2026-12-01 15:26:52 UTC  CROP  P18 P18_c03.jpg scan_box=948,2161,1605,2276 size=700x123 on=G03
2026-12-01 15:26:52 UTC  CROP  P18 P18_c04.jpg scan_box=217,2270,789,2343 size=700x89 on=G03
2026-12-01 15:26:52 UTC  CROP  P07 P07_c04.jpg scan_box=898,799,1310,866 size=700x114 on=G02
2026-12-01 15:26:52 UTC  CROP  P05 P05_c03.jpg scan_box=1332,628,1636,749 size=700x279 on=G02
2026-12-01 15:26:52 UTC  CROP  P04 P04_c02.jpg scan_box=1110,356,1663,437 size=700x103 on=G01
2026-12-01 15:27:12 UTC  READINGS  places=9 letters=15 seen_sha256=15282d439fa4de46336cd577c443fd75f7f353d872be24603df6a706571e6a03
2026-12-01 15:27:26 UTC  CROP  P04 P04_c03.jpg scan_box=510,388,618,457 size=700x447 on=G01
2026-12-01 15:27:26 UTC  CROP  P07 P07_c05.jpg scan_box=919,810,1169,850 size=700x112 on=G02
2026-12-01 15:27:26 UTC  CROP  P05 P05_c04.jpg scan_box=710,618,872,688 size=700x302 on=G02
2026-12-01 15:27:26 UTC  CROP  P18 P18_c05.jpg scan_box=1025,2188,1389,2221 size=700x63 on=G03
2026-12-01 15:27:26 UTC  CROP  P18 P18_c06.jpg scan_box=809,2276,1105,2333 size=700x135 on=G03
2026-12-01 15:27:26 UTC  CROP  P18 P18_c07.jpg scan_box=1014,2211,1373,2284 size=700x142 on=G03
2026-12-01 15:28:43 UTC  APPLY  places=9 changed=5 page_sha256=f51a74deedb8f7af4e4f3f45fbf21c5385bd0c1fcfad4dbfb01c4686dba80bd3 answers_sha256=159efa5dcd31b3ad544c1706b70ad18ad08a8f590c80b0cf2fb3a1c6daa8e9b4 unknown_commands=0
2026-12-01 15:28:44 UTC  DONE  all conditions hold
2026-12-01 15:38:53 UTC  DONE  all conditions hold
```

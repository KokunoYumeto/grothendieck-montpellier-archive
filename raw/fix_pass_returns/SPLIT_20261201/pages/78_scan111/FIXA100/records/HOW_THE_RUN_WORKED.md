# How the run worked: FIXA100_78_111

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA100_78_111

Page: cote 78, scan 111. Written by tools/done.py from out/progress.log, 2026-12-01 15:48:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 46 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

46 places listed.

| by choice | places |
|---|---|
| a letter | 45 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 9 |
| SKELETON | 34 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 35 |
| medium | 11 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:21:01 UTC  PLACES  places=46 pictures=7 his=0 placed_by_map=45
2026-12-01 15:22:01 UTC  CROP  P02 P02_c01.jpg scan_box=1459,107,1663,176 size=700x237
2026-12-01 15:22:01 UTC  CROP  P02 P02_c02.jpg scan_box=174,136,392,212 size=700x244
2026-12-01 15:22:01 UTC  CROP  P05 P05_c01.jpg scan_box=331,243,425,298 size=700x410
2026-12-01 15:22:01 UTC  CROP  P06 P06_c01.jpg scan_box=567,244,709,306 size=700x306
2026-12-01 15:22:01 UTC  CROP  P08 P08_c01.jpg scan_box=1044,314,1523,409 size=700x139
2026-12-01 15:22:01 UTC  CROP  P08 P08_c02.jpg scan_box=204,394,520,473 size=700x175
2026-12-01 15:22:01 UTC  CROP  P15 P15_c01.jpg scan_box=1554,524,1653,590 size=700x467
2026-12-01 15:22:01 UTC  CROP  P16 P16_c01.jpg scan_box=201,581,764,655 size=700x92
2026-12-01 15:22:01 UTC  CROP  P19 P19_c01.jpg scan_box=619,761,999,851 size=700x166
2026-12-01 15:22:01 UTC  CROP  P20 P20_c01.jpg scan_box=633,835,890,914 size=700x215
2026-12-01 15:22:01 UTC  CROP  P23 P23_c01.jpg scan_box=1495,1104,1658,1175 size=700x305
2026-12-01 15:22:02 UTC  CROP  P34 P34_c01.jpg scan_box=275,1674,764,1740 size=700x94
2026-12-01 15:22:02 UTC  CROP  P34 P34_c02.jpg scan_box=754,1675,1184,1740 size=700x106
2026-12-01 15:22:02 UTC  CROP  P34 P34_c03.jpg scan_box=1172,1672,1551,1739 size=700x124
2026-12-01 15:22:02 UTC  CROP  P41 P41_c01.jpg scan_box=890,2027,1217,2089 size=700x133
2026-12-01 15:22:02 UTC  CROP  P46 P46_c01.jpg scan_box=23,2187,438,2303 size=700x196 on=page.jpg
2026-12-01 15:22:02 UTC  CROP  P46 P46_c02.jpg scan_box=426,2175,841,2303 size=700x216 on=page.jpg
2026-12-01 15:22:02 UTC  CROP  P46 P46_c03.jpg scan_box=251,2271,885,2343 size=700x79 on=page.jpg
2026-12-01 15:22:26 UTC  CROP  P46 P46_c04.jpg scan_box=848,2267,1220,2339 size=700x135 on=page.jpg
2026-12-01 15:22:26 UTC  CROP  P46 P46_c05.jpg scan_box=438,2191,901,2279 size=700x133 on=page.jpg
2026-12-01 15:22:26 UTC  CROP  P46 P46_c06.jpg scan_box=7,2207,438,2283 size=700x123 on=page.jpg
2026-12-01 15:23:55 UTC  READINGS  places=46 letters=91 seen_sha256=3a8b11df6149c1ebd081e0e42564459b08fa46cefb3d08248e21f654df77d861
2026-12-01 15:24:35 UTC  APPLY  places=46 changed=1 page_sha256=3300dcab253156c75eb862afae4fb87084c719183a3af885655d884b330c4a06 answers_sha256=24103bf97f7e592e9078be38378c0dde3f4e5b58c34d65bca8ded44191f24be2 unknown_commands=0
2026-12-01 15:24:36 UTC  DONE  all conditions hold
2026-12-01 15:45:56 UTC  DONE  all conditions hold
2026-12-01 15:48:52 UTC  DONE  all conditions hold
```

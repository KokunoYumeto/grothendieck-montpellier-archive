# How the run worked: Q157x3_52_157-3_257

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_52_157-3_257

Page: cote 157-3, scan 257. Written by tools/done.py from out/progress.log, 2026-12-03 18:29:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:09:06 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=13
2026-12-03 18:10:28 UTC  CROP  P02 P02_c01.jpg scan_box=1166,360,1266,432 size=700x504
2026-12-03 18:10:28 UTC  CROP  P03 P03_c01.jpg scan_box=266,680,391,761 size=700x454
2026-12-03 18:10:28 UTC  CROP  P04 P04_c01.jpg scan_box=248,884,372,965 size=700x457
2026-12-03 18:10:28 UTC  CROP  P06 P06_c01.jpg scan_box=1191,1205,1331,1293 size=700x440
2026-12-03 18:10:29 UTC  CROP  P07 P07_c01.jpg scan_box=936,1310,1111,1406 size=700x384
2026-12-03 18:10:29 UTC  CROP  P08 P08_c01.jpg scan_box=659,1702,914,1807 size=700x288
2026-12-03 18:10:29 UTC  CROP  P10 P10_c01.jpg scan_box=1102,1721,1309,1792 size=700x240
2026-12-03 18:10:29 UTC  CROP  P11 P11_c01.jpg scan_box=417,1863,850,1979 size=700x188
2026-12-03 18:10:29 UTC  CROP  P12 P12_c01.jpg scan_box=604,2109,1309,2242 size=700x132
2026-12-03 18:10:30 UTC  CROP  P14 P14_c01.jpg scan_box=1099,1537,1647,1773 size=700x301 on=page.jpg
2026-12-03 18:11:02 UTC  CROP  P06 P06_c02.jpg scan_box=230,1462,309,1541 size=700x700 on=G04
2026-12-03 18:11:02 UTC  CROP  P08 P08_c02.jpg scan_box=249,1711,487,1808 size=700x285
2026-12-03 18:11:40 UTC  READINGS  places=10 letters=10 seen_sha256=de71c849b46cb3f4df7c0cc1b25501277150508938b671ef26d7cf1020ed08ce
2026-12-03 18:14:26 UTC  APPLY  places=10 changed=9 page_sha256=2ae6aa82ed0ebaf68955abce9d4a9322b60c1c8a6c3846dc2287fe6594d1f628 answers_sha256=f815cf9d1212866d9de27d624a3f60503a75312de0ff371686a723dedaed3d74 unknown_commands=0
2026-12-03 18:14:26 UTC  DONE  all conditions hold
2026-12-03 18:29:20 UTC  DONE  all conditions hold
```

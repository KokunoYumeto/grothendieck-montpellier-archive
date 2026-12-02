# How the run worked: Q161x3_06_161-3_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_06_161-3_037

Page: cote 161-3, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:33:49 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=20
2026-12-02 08:34:33 UTC  CROP  P01 P01_c01.jpg scan_box=848,82,919,149 size=700x661
2026-12-02 08:34:33 UTC  CROP  P02 P02_c01.jpg scan_box=341,125,511,213 size=700x362
2026-12-02 08:34:33 UTC  CROP  P04 P04_c01.jpg scan_box=135,193,506,348 size=700x292 on=page.jpg
2026-12-02 08:34:34 UTC  CROP  P05 P05_c01.jpg scan_box=318,318,643,414 size=700x207
2026-12-02 08:34:34 UTC  CROP  P05 P05_c02.jpg scan_box=663,314,1180,405 size=700x123
2026-12-02 08:34:34 UTC  CROP  P06 P06_c01.jpg scan_box=1387,395,1674,504 size=700x266
2026-12-02 08:34:34 UTC  CROP  P07 P07_c01.jpg scan_box=414,452,594,529 size=700x299
2026-12-02 08:34:34 UTC  CROP  P08 P08_c01.jpg scan_box=1330,468,1674,571 size=700x210
2026-12-02 08:34:34 UTC  CROP  P10 P10_c01.jpg scan_box=685,631,1343,724 size=700x99
2026-12-02 08:34:35 UTC  CROP  P11 P11_c01.jpg scan_box=912,1238,1069,1288 size=700x223
2026-12-02 08:34:35 UTC  CROP  P12 P12_c01.jpg scan_box=1164,1235,1321,1309 size=700x330
2026-12-02 08:34:35 UTC  CROP  P15 P15_c01.jpg scan_box=1014,1418,1241,1498 size=700x247
2026-12-02 08:34:35 UTC  CROP  P16 P16_c01.jpg scan_box=444,1558,1017,1647 size=700x109
2026-12-02 08:34:35 UTC  CROP  P17 P17_c01.jpg scan_box=1166,1571,1628,1680 size=700x165
2026-12-02 08:34:35 UTC  CROP  P18 P18_c01.jpg scan_box=823,1717,1033,1778 size=700x203
2026-12-02 08:34:36 UTC  CROP  P20 P20_c01.jpg scan_box=1338,1868,1454,1943 size=700x453
2026-12-02 08:34:36 UTC  CROP  P20 P20_c02.jpg scan_box=1332,1934,1615,1996 size=700x153
2026-12-02 08:34:36 UTC  CROP  P20 P20_c03.jpg scan_box=856,1973,955,2046 size=700x516
2026-12-02 08:34:36 UTC  CROP  P11 P11_c02.jpg scan_box=251,773,916,1025 size=700x265 on=page.jpg
2026-12-02 08:34:36 UTC  CROP  P11 P11_c03.jpg scan_box=900,773,1616,1025 size=700x246 on=page.jpg
2026-12-02 08:35:19 UTC  CROP  P20 P20_c04.jpg scan_box=1457,1935,1544,1991 size=700x451 on=G06
2026-12-02 08:35:54 UTC  READINGS  places=15 letters=30 seen_sha256=afcad8e737e5bb268d1c23bb34dc6c5d3785cacc9919d0e13da6c6a7eb3af2c1
2026-12-02 08:37:16 UTC  APPLY  places=15 changed=7 page_sha256=f44700f65a4332df7c98cbb5bc1dad055d98f48a86ba4d54afc7c820b12cf688 answers_sha256=9f6fbeefebe818aba03e732b0ac57f8adf3f7fc9d33ad783d4dba46619345ed7 unknown_commands=0
2026-12-02 08:37:16 UTC  DONE  all conditions hold
2026-12-02 08:59:21 UTC  DONE  all conditions hold
2026-12-02 09:01:41 UTC  DONE  all conditions hold
```

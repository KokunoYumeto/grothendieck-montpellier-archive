# How the run worked: Q10s_05_10_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_05_10_066

Page: cote 10, scan 66. Written by tools/done.py from out/progress.log, 2026-12-02 16:01:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:55:05 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=26
2026-12-02 15:56:27 UTC  CROP  P02 P02_c01.jpg scan_box=1192,204,1324,275 size=700x377
2026-12-02 15:56:28 UTC  CROP  P03 P03_c01.jpg scan_box=1472,288,1622,341 size=700x247
2026-12-02 15:56:28 UTC  CROP  P05 P05_c01.jpg scan_box=1017,357,1166,424 size=700x315
2026-12-02 15:56:28 UTC  CROP  P09 P09_c01.jpg scan_box=934,638,1052,712 size=700x439
2026-12-02 15:56:28 UTC  CROP  P11 P11_c01.jpg scan_box=660,771,789,847 size=700x412
2026-12-02 15:56:28 UTC  CROP  P11 P11_c02.jpg scan_box=995,765,1165,862 size=700x399
2026-12-02 15:56:28 UTC  CROP  P17 P17_c01.jpg scan_box=757,1205,888,1280 size=700x401
2026-12-02 15:56:29 UTC  CROP  P18 P18_c01.jpg scan_box=1047,1193,1186,1269 size=700x383
2026-12-02 15:56:29 UTC  CROP  P19 P19_c01.jpg scan_box=1441,1207,1668,1267 size=700x185
2026-12-02 15:56:29 UTC  CROP  P21 P21_c01.jpg scan_box=276,1415,510,1481 size=700x197
2026-12-02 15:56:29 UTC  CROP  P22 P22_c01.jpg scan_box=631,1543,1189,1648 size=700x132
2026-12-02 15:56:29 UTC  CROP  P23 P23_c01.jpg scan_box=578,1677,824,1757 size=700x228
2026-12-02 15:56:29 UTC  CROP  P24 P24_c01.jpg scan_box=1131,1827,1516,1908 size=700x147
2026-12-02 15:56:29 UTC  CROP  P26 P26_c01.jpg scan_box=281,2053,1508,2124 size=700x41
2026-12-02 15:57:43 UTC  CROP  P16 P16_c01.jpg scan_box=1347,1134,1485,1215 size=700x411
2026-12-02 15:57:43 UTC  CROP  P24 P24_c02.jpg scan_box=281,1907,583,1980 size=700x169
2026-12-02 15:57:43 UTC  CROP  P22 P22_c02.jpg scan_box=816,1547,888,1633 size=586x700
2026-12-02 15:58:53 UTC  READINGS  places=13 letters=13 seen_sha256=a83b31d5155c21ca98fcd08af597c1efc0737579078cafc72056a5a851751a93
2026-12-02 16:01:05 UTC  APPLY  places=13 changed=10 page_sha256=e7fc3f875a9da32a91af5e33455a6a029cc3cd959f153efef9d7662223c9a092 answers_sha256=641880e5732baeb3abeda0a560a95ba09eee3640d795348401e5f92b008216d8 unknown_commands=0
2026-12-02 16:01:05 UTC  DONE  all conditions hold
```

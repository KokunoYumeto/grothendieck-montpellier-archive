# How the run worked: Q85_06_85_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_06_85_031

Page: cote 85, scan 31. Written by tools/done.py from out/progress.log, 2026-12-02 09:26:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:46:52 UTC  PLACES  places=15 pictures=7 his=0 placed_by_map=28
2026-12-02 08:47:33 UTC  CROP  P02 P02_c01.jpg scan_box=714,47,953,115 size=700x199
2026-12-02 08:47:33 UTC  CROP  P04 P04_c01.jpg scan_box=283,270,519,335 size=700x193
2026-12-02 08:47:34 UTC  CROP  P05 P05_c01.jpg scan_box=358,365,671,451 size=700x192
2026-12-02 08:47:34 UTC  CROP  P09 P09_c01.jpg scan_box=684,738,1318,820 size=700x91
2026-12-02 08:47:34 UTC  CROP  P12 P12_c01.jpg scan_box=315,1145,455,1212 size=700x335
2026-12-02 08:47:34 UTC  CROP  P17 P17_c01.jpg scan_box=980,1320,1043,1390 size=630x700
2026-12-02 08:47:34 UTC  CROP  P18 P18_c01.jpg scan_box=1105,1352,1199,1415 size=700x469
2026-12-02 08:47:34 UTC  CROP  P21 P21_c01.jpg scan_box=1327,1441,1455,1497 size=700x306
2026-12-02 08:47:35 UTC  CROP  P22 P22_c01.jpg scan_box=1455,1439,1571,1517 size=700x471
2026-12-02 08:47:35 UTC  CROP  P23 P23_c01.jpg scan_box=1378,1530,1528,1584 size=700x252
2026-12-02 08:47:35 UTC  CROP  P24 P24_c01.jpg scan_box=436,1642,537,1729 size=700x603
2026-12-02 08:47:35 UTC  CROP  P25 P25_c01.jpg scan_box=790,1731,1074,1790 size=700x145
2026-12-02 08:47:35 UTC  CROP  P26 P26_c01.jpg scan_box=397,1774,687,1855 size=700x196
2026-12-02 08:47:35 UTC  CROP  P28 P28_c01.jpg scan_box=922,2196,1107,2276 size=700x303
2026-12-02 08:47:36 UTC  CROP  P29 P29_c01.jpg scan_box=186,1792,403,1884 size=700x297 on=G05
2026-12-02 08:48:25 UTC  READINGS  places=15 letters=30 seen_sha256=9952abc259a73b45ff66b67f9e85cb63f60776ead7cc262f35ea60e09a85f5df
2026-12-02 08:50:38 UTC  APPLY  places=15 changed=5 page_sha256=9d27c2ddd7beb6c8323a9b57b1476f6059fd439c2690d314340fbe351a98b2f9 answers_sha256=5296639309d362c24a57eec45382f6c7d19e2477fd27a1c167da0128312dc3de unknown_commands=0
2026-12-02 08:50:38 UTC  DONE  all conditions hold
2026-12-02 09:26:19 UTC  DONE  all conditions hold
```

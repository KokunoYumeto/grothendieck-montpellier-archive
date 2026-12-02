# How the run worked: Q31_03_31_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_03_31_066

Page: cote 31, scan 66. Written by tools/done.py from out/progress.log, 2026-12-02 09:49:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:04:46 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=13
2026-12-02 09:05:55 UTC  CROP  P02 P02_c01.jpg scan_box=621,110,692,201 size=546x700
2026-12-02 09:05:55 UTC  CROP  P03 P03_c01.jpg scan_box=1143,106,1626,199 size=700x135
2026-12-02 09:05:55 UTC  CROP  P04 P04_c01.jpg scan_box=346,215,508,285 size=700x302
2026-12-02 09:05:55 UTC  CROP  P06 P06_c01.jpg scan_box=1164,297,1295,412 size=700x615
2026-12-02 09:05:55 UTC  CROP  P06 P06_c02.jpg scan_box=1421,272,1600,432 size=700x626
2026-12-02 09:05:55 UTC  CROP  P07 P07_c01.jpg scan_box=264,607,398,699 size=700x481
2026-12-02 09:05:55 UTC  CROP  P08 P08_c01.jpg scan_box=890,750,1048,836 size=700x381
2026-12-02 09:05:56 UTC  CROP  P09 P09_c01.jpg scan_box=700,922,835,1007 size=700x441
2026-12-02 09:05:56 UTC  CROP  P09 P09_c02.jpg scan_box=892,922,1002,1005 size=700x528
2026-12-02 09:05:56 UTC  CROP  P10 P10_c01.jpg scan_box=1249,1245,1384,1319 size=700x384
2026-12-02 09:05:56 UTC  CROP  P11 P11_c01.jpg scan_box=355,1408,495,1486 size=700x390
2026-12-02 09:05:56 UTC  CROP  P12 P12_c01.jpg scan_box=977,1584,1087,1669 size=700x541
2026-12-02 09:05:56 UTC  CROP  P13 P13_c01.jpg scan_box=839,1673,965,1760 size=700x483
2026-12-02 09:05:57 UTC  CROP  P13 P13_c02.jpg scan_box=1005,1669,1105,1749 size=700x560
2026-12-02 09:06:43 UTC  READINGS  places=11 letters=21 seen_sha256=a49647bc6f9e68ac064bc4e1cba572582efe744b3c84b124f34b8c36840b10f0
2026-12-02 09:07:47 UTC  CROP  P13 P13_c03.jpg scan_box=592,1673,715,1743 size=700x398
2026-12-02 09:07:47 UTC  CROP  P06 P06_c03.jpg scan_box=254,208,753,288 size=700x112
2026-12-02 09:09:31 UTC  APPLY  places=11 changed=3 page_sha256=4d330a1492a9c74ab372ad581745f67a0ededd4e4c9aaa5dcc871b3ea7093ab2 answers_sha256=d70bd9d811f35a66d5224d5f04e5f07e01a9c33d3bab2615de5fae0b090531eb unknown_commands=0
2026-12-02 09:09:32 UTC  DONE  all conditions hold
2026-12-02 09:49:13 UTC  DONE  all conditions hold
```

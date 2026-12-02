# How the run worked: Q85_07_85_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_07_85_038

Page: cote 85, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 10:03:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:45:56 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=28
2026-12-02 09:46:44 UTC  CROP  P02 P02_c01.jpg scan_box=529,229,765,324 size=700x282
2026-12-02 09:46:45 UTC  CROP  P05 P05_c01.jpg scan_box=645,624,740,684 size=700x442
2026-12-02 09:46:45 UTC  CROP  P08 P08_c01.jpg scan_box=492,750,656,810 size=700x256
2026-12-02 09:46:45 UTC  CROP  P09 P09_c01.jpg scan_box=675,755,826,816 size=700x283
2026-12-02 09:46:45 UTC  CROP  P10 P10_c01.jpg scan_box=1149,757,1221,805 size=700x467
2026-12-02 09:46:45 UTC  CROP  P11 P11_c01.jpg scan_box=355,819,509,858 size=700x177
2026-12-02 09:46:45 UTC  CROP  P14 P14_c01.jpg scan_box=1346,953,1649,1047 size=700x217
2026-12-02 09:46:46 UTC  CROP  P15 P15_c01.jpg scan_box=1169,1050,1283,1113 size=700x387
2026-12-02 09:46:46 UTC  CROP  P17 P17_c01.jpg scan_box=1268,1117,1669,1188 size=700x124
2026-12-02 09:46:46 UTC  CROP  P19 P19_c01.jpg scan_box=358,1448,562,1521 size=700x250
2026-12-02 09:46:46 UTC  CROP  P21 P21_c01.jpg scan_box=336,1482,1000,1553 size=700x75
2026-12-02 09:46:46 UTC  CROP  P21 P21_c02.jpg scan_box=1014,1482,1635,1552 size=700x79
2026-12-02 09:46:46 UTC  CROP  P23 P23_c01.jpg scan_box=365,1621,752,1718 size=700x175
2026-12-02 09:46:46 UTC  CROP  P27 P27_c01.jpg scan_box=348,1804,714,1890 size=700x164
2026-12-02 09:47:28 UTC  READINGS  places=13 letters=26 seen_sha256=30f48823e90181fe3274e954db3769d4bfdd2e74d58343afbc0dd7a2ccbf5da8
2026-12-02 09:48:37 UTC  CROP  P21 P21_c03.jpg scan_box=526,1494,898,1539 size=700x85
2026-12-02 09:48:37 UTC  CROP  P17 P17_c02.jpg scan_box=1236,1192,1650,1278 size=700x145
2026-12-02 09:49:57 UTC  APPLY  places=13 changed=5 page_sha256=d604bf9e46d93a71e9f96c2c8956f57730cc3bca97cabf3d7c0d56727b0ef2fb answers_sha256=cd5c9d77c91766292369d8bcf2f0d0956245767f3991a0af104a1a9688566a72 unknown_commands=0
2026-12-02 09:49:57 UTC  DONE  all conditions hold
2026-12-02 10:03:19 UTC  DONE  all conditions hold
```

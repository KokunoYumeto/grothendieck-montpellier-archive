# How the run worked: P79_09_79_166

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_09_79_166

Page: cote 79, scan 166. Written by tools/done.py from out/progress.log, 2026-12-02 08:32:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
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
2026-12-02 08:06:00 UTC  PLACES  places=13 pictures=7 his=0 placed_by_map=19
2026-12-02 08:07:14 UTC  CROP  P02 P02_c01.jpg scan_box=1138,227,1665,297 size=700x93
2026-12-02 08:07:14 UTC  CROP  P02 P02_c02.jpg scan_box=680,290,1188,354 size=700x88
2026-12-02 08:07:14 UTC  CROP  P02 P02_c03.jpg scan_box=1299,329,1668,398 size=700x131
2026-12-02 08:07:14 UTC  CROP  P02 P02_c04.jpg scan_box=886,395,1218,464 size=700x145
2026-12-02 08:07:14 UTC  CROP  P03 P03_c01.jpg scan_box=357,521,610,601 size=700x221 on=G03
2026-12-02 08:07:14 UTC  CROP  P04 P04_c01.jpg scan_box=294,580,549,661 size=700x222 on=G03
2026-12-02 08:07:14 UTC  CROP  P05 P05_c01.jpg scan_box=788,557,1027,636 size=700x231 on=G03
2026-12-02 08:07:15 UTC  CROP  P08 P08_c01.jpg scan_box=1582,592,1674,654 size=700x472
2026-12-02 08:07:15 UTC  CROP  P09 P09_c01.jpg scan_box=591,870,786,964 size=700x337
2026-12-02 08:07:15 UTC  CROP  P13 P13_c01.jpg scan_box=664,1040,957,1099 size=700x141
2026-12-02 08:07:15 UTC  CROP  P15 P15_c01.jpg scan_box=765,1120,1075,1209 size=700x201
2026-12-02 08:07:15 UTC  CROP  P15 P15_c02.jpg scan_box=929,1193,1179,1276 size=700x232
2026-12-02 08:07:15 UTC  CROP  P16 P16_c01.jpg scan_box=616,1421,942,1638 size=700x466
2026-12-02 08:07:15 UTC  CROP  P16 P16_c02.jpg scan_box=1362,1504,1592,1587 size=700x253
2026-12-02 08:07:16 UTC  CROP  P17 P17_c01.jpg scan_box=610,1757,891,1833 size=700x189
2026-12-02 08:07:16 UTC  CROP  P17 P17_c02.jpg scan_box=1088,1740,1452,1824 size=700x162
2026-12-02 08:07:16 UTC  CROP  P18 P18_c01.jpg scan_box=641,1853,980,1940 size=700x180
2026-12-02 08:07:16 UTC  CROP  P19 P19_c01.jpg scan_box=546,1998,946,2104 size=700x186
2026-12-02 08:07:16 UTC  CROP  P19 P19_c02.jpg scan_box=566,2110,990,2200 size=700x149
2026-12-02 08:08:03 UTC  CROP  P20 P20_c01.jpg scan_box=12,247,432,823 size=510x700 on=page.jpg
2026-12-02 08:09:08 UTC  READINGS  places=13 letters=26 seen_sha256=83df380047c94561b5ff79cdfe8bc5783b22d9c37846f9c1bbfd6f5180cccbc8
2026-12-02 08:10:34 UTC  APPLY  places=13 changed=5 page_sha256=83cad37d0cad0e67f72fa8141b881815cb708af2b1e416e628112daa7161c341 answers_sha256=eb271c1eab356248dc667131811cbb3ee4bc5af9182bd52668929e8ca3dd51c7 unknown_commands=0
2026-12-02 08:10:34 UTC  DONE  all conditions hold
2026-12-02 08:32:30 UTC  DONE  all conditions hold
```

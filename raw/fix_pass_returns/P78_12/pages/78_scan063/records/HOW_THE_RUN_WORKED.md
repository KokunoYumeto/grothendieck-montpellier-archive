# How the run worked: P78_12_78_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_12_78_063

Page: cote 78, scan 63. Written by tools/done.py from out/progress.log, 2026-12-02 08:29:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:12:28 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=25
2026-12-02 08:13:45 UTC  CROP  P01 P01_c01.jpg scan_box=405,49,699,153 size=700x248
2026-12-02 08:13:46 UTC  CROP  P02 P02_c01.jpg scan_box=992,50,1094,142 size=700x631
2026-12-02 08:13:46 UTC  CROP  P05 P05_c01.jpg scan_box=1122,777,1516,869 size=700x163
2026-12-02 08:13:46 UTC  CROP  P05 P05_c02.jpg scan_box=1311,784,1474,835 size=700x219
2026-12-02 08:13:46 UTC  CROP  P08 P08_c01.jpg scan_box=612,1421,796,1508 size=700x331
2026-12-02 08:13:46 UTC  CROP  P08 P08_c02.jpg scan_box=862,1410,1159,1506 size=700x226
2026-12-02 08:13:46 UTC  CROP  P08 P08_c03.jpg scan_box=619,1523,793,1598 size=700x302
2026-12-02 08:13:46 UTC  CROP  P12 P12_c01.jpg scan_box=185,1861,439,1962 size=700x278
2026-12-02 08:13:47 UTC  CROP  P13 P13_c01.jpg scan_box=379,1801,572,1876 size=700x272
2026-12-02 08:13:47 UTC  CROP  P15 P15_c01.jpg scan_box=921,1948,1174,2035 size=700x241
2026-12-02 08:13:47 UTC  CROP  P19 P19_c01.jpg scan_box=168,2177,259,2261 size=700x646
2026-12-02 08:13:47 UTC  CROP  P23 P23_c01.jpg scan_box=664,2228,812,2326 size=700x464
2026-12-02 08:13:47 UTC  CROP  P25 P25_c01.jpg scan_box=1368,2252,1546,2326 size=700x291
2026-12-02 08:15:22 UTC  READINGS  places=12 letters=23 seen_sha256=3900af43b43a3bec1878f87970db5014c653e79441469cff0605e816d999cf01
2026-12-02 08:16:40 UTC  CROP  P15 P15_c02.jpg scan_box=685,142,775,212 size=700x544 on=G01
2026-12-02 08:16:40 UTC  CROP  P25 P25_c02.jpg scan_box=818,243,1125,335 size=700x210 on=page.jpg
2026-12-02 08:16:40 UTC  CROP  X01 X01_c01.jpg scan_box=1170,1824,1416,1905 size=700x230 on=G05
2026-12-02 08:19:10 UTC  APPLY  places=12 changed=6 page_sha256=ffbcc4a2f451ad2bef9182051536f6f32825fa4f32302a1e156ec8448e132566 answers_sha256=78251c7639f5d459cea513255a0d65c809f0d9e0807cacf1c048d7a456f27589 unknown_commands=0
2026-12-02 08:19:11 UTC  DONE  all conditions hold
2026-12-02 08:22:48 UTC  APPLY  places=12 changed=6 page_sha256=ffbcc4a2f451ad2bef9182051536f6f32825fa4f32302a1e156ec8448e132566 answers_sha256=48ffb4652ca35c5f018e6099c26750587880be3575803ef586e92f0ada26db2c unknown_commands=0
2026-12-02 08:22:48 UTC  DONE  all conditions hold
2026-12-02 08:29:40 UTC  DONE  all conditions hold
```

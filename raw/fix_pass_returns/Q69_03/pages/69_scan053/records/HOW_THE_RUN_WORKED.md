# How the run worked: Q69_03_69_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q69_03_69_053

Page: cote 69, scan 53. Written by tools/done.py from out/progress.log, 2026-12-02 09:30:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 6 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 18 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 16 |
| kept, without a close-up | 3 |

Changed without a close-up: P31 (none (G05 x1.00)).

## The log

```
2026-12-02 08:54:13 UTC  PLACES  places=27 pictures=6 his=0 placed_by_map=38
2026-12-02 08:55:50 UTC  CROP  P01 P01_c01.jpg scan_box=241,37,684,94 size=700x90
2026-12-02 08:55:50 UTC  CROP  P02 P02_c01.jpg scan_box=206,72,624,126 size=700x90
2026-12-02 08:55:50 UTC  CROP  P03 P03_c01.jpg scan_box=307,120,514,194 size=700x250
2026-12-02 08:55:50 UTC  CROP  P04 P04_c01.jpg scan_box=1076,180,1267,255 size=700x275
2026-12-02 08:55:50 UTC  CROP  P05 P05_c01.jpg scan_box=937,132,1370,195 size=700x102
2026-12-02 08:55:51 UTC  CROP  P07 P07_c01.jpg scan_box=584,326,1174,401 size=700x89
2026-12-02 08:55:51 UTC  CROP  P08 P08_c01.jpg scan_box=931,370,1159,447 size=700x236
2026-12-02 08:55:51 UTC  CROP  P10 P10_c01.jpg scan_box=687,467,812,519 size=700x291
2026-12-02 08:55:51 UTC  CROP  P12 P12_c01.jpg scan_box=260,584,772,668 size=700x115
2026-12-02 08:55:51 UTC  CROP  P12 P12_c02.jpg scan_box=955,643,1393,710 size=700x107
2026-12-02 08:55:51 UTC  CROP  P15 P15_c01.jpg scan_box=477,1029,611,1093 size=700x334 on=G03
2026-12-02 08:55:51 UTC  CROP  P17 P17_c01.jpg scan_box=880,1184,1025,1243 size=700x285 on=G04
2026-12-02 08:55:52 UTC  CROP  P18 P18_c01.jpg scan_box=1067,1175,1203,1248 size=700x376 on=page.jpg
2026-12-02 08:55:52 UTC  CROP  P19 P19_c01.jpg scan_box=458,1258,555,1314 size=700x404
2026-12-02 08:55:52 UTC  CROP  P20 P20_c01.jpg scan_box=491,1322,927,1407 size=700x136
2026-12-02 08:55:52 UTC  CROP  P22 P22_c01.jpg scan_box=843,1415,1023,1466 size=700x198
2026-12-02 08:55:52 UTC  CROP  P24 P24_c01.jpg scan_box=619,1478,888,1564 size=700x224
2026-12-02 08:55:52 UTC  CROP  P25 P25_c01.jpg scan_box=391,1573,679,1639 size=700x160
2026-12-02 08:55:53 UTC  CROP  P26 P26_c01.jpg scan_box=943,1571,1037,1635 size=700x477
2026-12-02 08:55:53 UTC  CROP  P28 P28_c01.jpg scan_box=620,1642,707,1697 size=700x443
2026-12-02 08:55:53 UTC  CROP  P29 P29_c01.jpg scan_box=769,1639,981,1718 size=700x261
2026-12-02 08:55:53 UTC  CROP  P36 P36_c01.jpg scan_box=973,2017,1241,2072 size=700x144
2026-12-02 08:57:11 UTC  READINGS  places=27 letters=53 seen_sha256=f3fa237b5f3fe97b99514bf69c5c1b4ca5ff23363f8111f36a1b3e2b43ea12b9
2026-12-02 08:58:22 UTC  CROP  P23 P23_c01.jpg scan_box=846,1412,1128,1471 size=700x146
2026-12-02 08:58:22 UTC  CROP  P21 P21_c01.jpg scan_box=369,1416,673,1484 size=700x157
2026-12-02 08:58:22 UTC  CROP  X01 X01_c01.jpg scan_box=1114,1793,1459,1886 size=700x189 on=page.jpg
2026-12-02 09:00:01 UTC  APPLY  places=27 changed=8 page_sha256=ed3f195e0c39682e425bce840f9571b53e6da11137d1404c2b3002ed9f9099c2 answers_sha256=ea2289e1be5293d1f6f0eaa297a385bc36a0076012c6ad288d342d9534f7755f unknown_commands=0
2026-12-02 09:00:01 UTC  DONE  all conditions hold
2026-12-02 09:30:36 UTC  DONE  all conditions hold
```

# How the run worked: Q121_11_121_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_11_121_018

Page: cote 121, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 09:51:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 6 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:17:46 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=23
2026-12-02 09:19:47 UTC  CROP  P01 P01_c01.jpg scan_box=652,122,1013,223 size=700x196
2026-12-02 09:19:47 UTC  CROP  P02 P02_c01.jpg scan_box=1185,205,1649,296 size=700x137
2026-12-02 09:19:47 UTC  CROP  P02 P02_c02.jpg scan_box=245,281,722,346 size=700x95
2026-12-02 09:19:47 UTC  CROP  P03 P03_c01.jpg scan_box=1248,330,1538,415 size=700x205
2026-12-02 09:19:47 UTC  CROP  P04 P04_c01.jpg scan_box=798,428,920,524 size=700x551
2026-12-02 09:19:47 UTC  CROP  P06 P06_c01.jpg scan_box=261,532,526,622 size=700x238
2026-12-02 09:19:48 UTC  CROP  P07 P07_c01.jpg scan_box=267,749,359,811 size=700x472
2026-12-02 09:19:48 UTC  CROP  P08 P08_c01.jpg scan_box=796,827,1017,935 size=700x342
2026-12-02 09:19:48 UTC  CROP  P10 P10_c01.jpg scan_box=296,1100,848,1177 size=700x98
2026-12-02 09:19:48 UTC  CROP  P11 P11_c01.jpg scan_box=518,1169,787,1307 size=700x359
2026-12-02 09:19:48 UTC  CROP  P11 P11_c02.jpg scan_box=809,1175,1064,1304 size=700x354
2026-12-02 09:19:48 UTC  CROP  P13 P13_c01.jpg scan_box=480,1471,1004,1540 size=700x92
2026-12-02 09:19:48 UTC  CROP  P13 P13_c02.jpg scan_box=1064,1458,1635,1547 size=700x109
2026-12-02 09:19:49 UTC  CROP  P14 P14_c01.jpg scan_box=862,1589,1070,1686 size=700x326
2026-12-02 09:19:49 UTC  CROP  P15 P15_c01.jpg scan_box=756,1721,900,1791 size=700x340
2026-12-02 09:19:49 UTC  CROP  P16 P16_c01.jpg scan_box=434,1811,601,1937 size=700x528
2026-12-02 09:19:49 UTC  CROP  P17 P17_c01.jpg scan_box=516,1806,609,1932 size=517x700
2026-12-02 09:19:49 UTC  CROP  P19 P19_c01.jpg scan_box=644,1951,885,2067 size=700x337
2026-12-02 09:19:49 UTC  CROP  P20 P20_c01.jpg scan_box=893,1949,1207,2066 size=700x261
2026-12-02 09:19:50 UTC  CROP  P21 P21_c01.jpg scan_box=348,2063,654,2152 size=700x204
2026-12-02 09:21:34 UTC  READINGS  places=18 letters=36 seen_sha256=7693f9317295bb9eb8450ffefbf17af0c21bd52304fd74c7cf86d38c8c5de42c
2026-12-02 09:23:45 UTC  CROP  P02 P02_c03.jpg scan_box=1120,95,1570,239 size=700x224
2026-12-02 09:23:45 UTC  CROP  P08 P08_c02.jpg scan_box=1349,1521,1619,1602 size=700x210 on=G04
2026-12-02 09:23:46 UTC  CROP  X01 X01_c01.jpg scan_box=660,130,1010,222 size=700x184 on=G01
2026-12-02 09:23:46 UTC  CROP  X02 X02_c01.jpg scan_box=727,630,1168,752 size=700x194 on=G02
2026-12-02 09:23:46 UTC  CROP  X03 X03_c01.jpg scan_box=700,748,1080,834 size=700x158 on=G02
2026-12-02 09:23:46 UTC  CROP  X04 X04_c01.jpg scan_box=714,938,1039,1043 size=700x226 on=G02
2026-12-02 09:23:46 UTC  CROP  X05 X05_c01.jpg scan_box=1109,1035,1453,1136 size=700x206 on=G03
2026-12-02 09:23:46 UTC  CROP  X06 X06_c01.jpg scan_box=1371,2155,1628,2262 size=700x291 on=G06
2026-12-02 09:23:46 UTC  CROP  X07 X07_c01.jpg scan_box=1423,36,1510,110 size=700x595 on=G01
2026-12-02 09:26:30 UTC  APPLY-STOPPED  out/extra.tsv, row 7: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 09:27:05 UTC  APPLY  places=18 changed=15 page_sha256=92cde305e4fa392379a44e4686461855ad9e8808f2d101eecf68e3d1c734d97c answers_sha256=8b241cb175dc8089a2b287fa044a5b4d6b9cfb169f6e753bd25f0959a2817443 unknown_commands=0
2026-12-02 09:27:05 UTC  DONE  all conditions hold
2026-12-02 09:49:45 UTC  APPLY  places=18 changed=15 page_sha256=92cde305e4fa392379a44e4686461855ad9e8808f2d101eecf68e3d1c734d97c answers_sha256=85162cca74691e9f5d38294b4c50c66e91fd8ae963c0e0f19dee296ed9ce246e unknown_commands=0
2026-12-02 09:49:46 UTC  DONE  all conditions hold
2026-12-02 09:51:21 UTC  DONE  all conditions hold
```

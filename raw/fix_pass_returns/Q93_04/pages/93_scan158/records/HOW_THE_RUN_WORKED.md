# How the run worked: Q93_04_93_158

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_04_93_158

Page: cote 93, scan 158. Written by tools/done.py from out/progress.log, 2026-12-02 09:47:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:32:21 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=24
2026-12-02 09:34:30 UTC  CROP  P01 P01_c01.jpg scan_box=1248,94,1430,176 size=700x315
2026-12-02 09:34:30 UTC  CROP  P03 P03_c01.jpg scan_box=310,243,649,321 size=700x161
2026-12-02 09:34:30 UTC  CROP  P04 P04_c01.jpg scan_box=641,256,1123,325 size=700x100
2026-12-02 09:34:30 UTC  CROP  P05 P05_c01.jpg scan_box=1119,255,1304,310 size=700x208
2026-12-02 09:34:30 UTC  CROP  P06 P06_c01.jpg scan_box=452,302,638,375 size=700x275
2026-12-02 09:34:30 UTC  CROP  P07 P07_c01.jpg scan_box=838,408,1025,460 size=700x195
2026-12-02 09:34:30 UTC  CROP  P08 P08_c01.jpg scan_box=492,464,690,569 size=700x371
2026-12-02 09:34:31 UTC  CROP  P09 P09_c01.jpg scan_box=1404,568,1563,648 size=700x352
2026-12-02 09:34:31 UTC  CROP  P10 P10_c01.jpg scan_box=840,775,984,877 size=700x496
2026-12-02 09:34:31 UTC  CROP  P10 P10_c02.jpg scan_box=1036,794,1184,880 size=700x407
2026-12-02 09:34:31 UTC  CROP  P11 P11_c01.jpg scan_box=1190,933,1454,1028 size=700x252
2026-12-02 09:34:31 UTC  CROP  P11 P11_c02.jpg scan_box=951,1030,1291,1120 size=700x185
2026-12-02 09:34:31 UTC  CROP  P11 P11_c03.jpg scan_box=1392,1023,1616,1112 size=700x278
2026-12-02 09:34:32 UTC  CROP  P12 P12_c01.jpg scan_box=689,1198,794,1264 size=700x440
2026-12-02 09:34:32 UTC  CROP  P13 P13_c01.jpg scan_box=696,1257,803,1345 size=700x576
2026-12-02 09:34:32 UTC  CROP  P15 P15_c01.jpg scan_box=917,1444,1066,1554 size=700x517
2026-12-02 09:34:32 UTC  CROP  P16 P16_c01.jpg scan_box=601,1556,1209,1664 size=700x124
2026-12-02 09:34:32 UTC  CROP  P17 P17_c01.jpg scan_box=312,1640,742,1752 size=700x182
2026-12-02 09:34:32 UTC  CROP  P19 P19_c01.jpg scan_box=717,1714,1150,1800 size=700x139
2026-12-02 09:34:32 UTC  CROP  P20 P20_c01.jpg scan_box=960,1768,1046,1825 size=700x464
2026-12-02 09:34:33 UTC  CROP  P21 P21_c01.jpg scan_box=1154,1708,1451,1825 size=700x276
2026-12-02 09:34:33 UTC  CROP  P23 P23_c01.jpg scan_box=295,1916,448,2020 size=700x476
2026-12-02 09:34:33 UTC  CROP  P24 P24_c01.jpg scan_box=872,1928,1009,2010 size=700x419
2026-12-02 09:36:13 UTC  READINGS  places=20 letters=40 seen_sha256=b3235614326ec8531203a337138978a4685c8ab8b8117ad6b9d316bbf70afa6e
2026-12-02 09:37:38 UTC  CROP  P18 P18_c01.jpg scan_box=598,1754,773,1843 size=700x356
2026-12-02 09:37:38 UTC  CROP  P14 P14_c01.jpg scan_box=1164,1206,1291,1282 size=700x419
2026-12-02 09:37:38 UTC  CROP  X01 X01_c01.jpg scan_box=1170,126,1356,182 size=700x211 on=G01
2026-12-02 09:40:29 UTC  APPLY  places=20 changed=13 page_sha256=eafd81fa2da1e4ada611daf7aa13f2201475e637953fddfeaf9e3dbf64ffc483 answers_sha256=2334ddf548459fd3e3c3b88e4e46e1722a852cf060be48f33018cb630cbeb51a unknown_commands=0
2026-12-02 09:40:29 UTC  DONE  all conditions hold
2026-12-02 09:47:18 UTC  DONE  all conditions hold
```

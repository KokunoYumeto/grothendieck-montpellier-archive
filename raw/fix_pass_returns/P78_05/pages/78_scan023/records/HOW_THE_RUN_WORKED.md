# How the run worked: P78_05_78_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_05_78_023

Page: cote 78, scan 23. Written by tools/done.py from out/progress.log, 2026-12-01 18:40:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 18:35:39 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=29
2026-12-01 18:36:28 UTC  CROP  P01 P01_c01.jpg scan_box=983,19,1277,87 size=700x162
2026-12-01 18:36:29 UTC  CROP  P02 P02_c01.jpg scan_box=1400,183,1600,268 size=700x298
2026-12-01 18:36:30 UTC  CROP  P04 P04_c01.jpg scan_box=1435,393,1658,472 size=700x248
2026-12-01 18:36:31 UTC  CROP  P06 P06_c01.jpg scan_box=697,579,1347,722 size=700x154
2026-12-01 18:36:32 UTC  CROP  P12 P12_c01.jpg scan_box=1319,995,1563,1094 size=700x284
2026-12-01 18:36:33 UTC  CROP  P13 P13_c01.jpg scan_box=937,1097,1150,1193 size=700x315
2026-12-01 18:36:34 UTC  CROP  P13 P13_c02.jpg scan_box=1199,1103,1593,1191 size=700x156
2026-12-01 18:36:35 UTC  CROP  P14 P14_c01.jpg scan_box=552,1212,748,1296 size=700x300
2026-12-01 18:36:36 UTC  CROP  P17 P17_c01.jpg scan_box=1196,1285,1285,1345 size=700x472
2026-12-01 18:36:38 UTC  CROP  P18 P18_c01.jpg scan_box=716,1340,853,1422 size=700x419
2026-12-01 18:36:39 UTC  CROP  P19 P19_c01.jpg scan_box=1316,1318,1440,1457 size=624x700
2026-12-01 18:36:40 UTC  CROP  P20 P20_c01.jpg scan_box=369,1459,938,1534 size=700x92
2026-12-01 18:36:42 UTC  CROP  P21 P21_c01.jpg scan_box=374,1558,477,1670 size=644x700
2026-12-01 18:36:44 UTC  CROP  P22 P22_c01.jpg scan_box=691,1601,841,1672 size=700x331
2026-12-01 18:36:45 UTC  CROP  P23 P23_c01.jpg scan_box=872,1672,1273,1762 size=700x157
2026-12-01 18:36:46 UTC  CROP  P24 P24_c01.jpg scan_box=397,1807,1336,1921 size=700x85
2026-12-01 18:36:48 UTC  CROP  P07 P07_c01.jpg scan_box=937,708,1067,792 size=700x452
2026-12-01 18:36:50 UTC  CROP  P11 P11_c01.jpg scan_box=673,1004,872,1081 size=700x271
2026-12-01 18:36:50 UTC  CROP  P15 P15_c01.jpg scan_box=1406,1214,1628,1285 size=700x224
2026-12-01 18:36:51 UTC  CROP  P16 P16_c01.jpg scan_box=822,1274,1129,1343 size=700x157
2026-12-01 18:37:42 UTC  READINGS  places=18 letters=36 seen_sha256=88ec070429ca7030d8fe1220fefd7543e2f38a954a22e60845781702689ca602
2026-12-01 18:38:52 UTC  CROP  P16 P16_c02.jpg scan_box=347,1292,501,1360 size=700x309
2026-12-01 18:40:01 UTC  APPLY  places=18 changed=3 page_sha256=66ba1680c1946d42a93f7b288d7063ad37d814009ce7c44ffda4958a4a71f987 answers_sha256=8b712fd273494752d8c5585b99114d5e1e920c703e889ff675354d31d7660a5a unknown_commands=0
2026-12-01 18:40:01 UTC  DONE  all conditions hold
```

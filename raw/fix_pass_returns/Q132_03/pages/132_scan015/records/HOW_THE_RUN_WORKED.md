# How the run worked: Q132_03_132_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q132_03_132_015

Page: cote 132, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 09:55:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 20 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 17 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:59:19 UTC  PLACES  places=25 pictures=7 his=0 placed_by_map=46
2026-12-02 09:01:05 UTC  CROP  P05 P05_c01.jpg scan_box=565,150,988,249 size=700x164
2026-12-02 09:01:06 UTC  CROP  P07 P07_c01.jpg scan_box=729,245,1017,297 size=700x126
2026-12-02 09:01:06 UTC  CROP  P11 P11_c01.jpg scan_box=452,357,634,420 size=700x242
2026-12-02 09:01:06 UTC  CROP  P12 P12_c01.jpg scan_box=596,449,886,593 size=700x348
2026-12-02 09:01:06 UTC  CROP  P13 P13_c01.jpg scan_box=544,692,1046,847 size=700x216
2026-12-02 09:01:06 UTC  CROP  P14 P14_c01.jpg scan_box=891,869,1005,916 size=700x289
2026-12-02 09:01:06 UTC  CROP  P15 P15_c01.jpg scan_box=285,934,403,997 size=700x374
2026-12-02 09:01:07 UTC  CROP  P16 P16_c01.jpg scan_box=388,1012,504,1062 size=700x302
2026-12-02 09:01:07 UTC  CROP  P17 P17_c01.jpg scan_box=531,1002,740,1073 size=700x238
2026-12-02 09:01:07 UTC  CROP  P19 P19_c01.jpg scan_box=600,1069,825,1142 size=700x227
2026-12-02 09:01:07 UTC  CROP  P21 P21_c01.jpg scan_box=585,1342,688,1392 size=700x340
2026-12-02 09:01:25 UTC  CROP  P22 P22_c01.jpg scan_box=485,1377,1125,1553 size=700x192
2026-12-02 09:01:25 UTC  CROP  P22 P22_c02.jpg scan_box=922,1394,1111,1544 size=700x556
2026-12-02 09:01:25 UTC  CROP  P23 P23_c01.jpg scan_box=502,1602,578,1655 size=700x488
2026-12-02 09:01:25 UTC  CROP  P24 P24_c01.jpg scan_box=775,1588,844,1649 size=700x619
2026-12-02 09:01:25 UTC  CROP  P27 P27_c01.jpg scan_box=815,1661,899,1723 size=700x517
2026-12-02 09:01:26 UTC  CROP  P29 P29_c01.jpg scan_box=1163,1656,1443,1727 size=700x178
2026-12-02 09:01:26 UTC  CROP  P36 P36_c01.jpg scan_box=611,1890,966,2060 size=700x335
2026-12-02 09:01:26 UTC  CROP  P38 P38_c01.jpg scan_box=1216,2065,1281,2140 size=607x700
2026-12-02 09:01:26 UTC  CROP  P41 P41_c01.jpg scan_box=1355,2141,1621,2207 size=700x174
2026-12-02 09:01:26 UTC  CROP  P43 P43_c01.jpg scan_box=1060,2213,1418,2291 size=700x153
2026-12-02 09:01:26 UTC  CROP  P44 P44_c01.jpg scan_box=855,2280,923,2333 size=700x546
2026-12-02 09:02:59 UTC  READINGS  places=25 letters=50 seen_sha256=408ce03a486a76e01bc031fc239157af488644792b4811100f7f54f74de3ef2c
2026-12-02 09:04:39 UTC  CROP  P22 P22_c03.jpg scan_box=526,1487,667,1557 size=700x348
2026-12-02 09:04:40 UTC  CROP  P08 P08_c01.jpg scan_box=299,246,596,349 size=700x243
2026-12-02 09:04:40 UTC  CROP  P06 P06_c01.jpg scan_box=508,241,735,298 size=700x176 on=G01
2026-12-02 09:04:40 UTC  CROP  P30 P30_c01.jpg scan_box=1465,1643,1609,1713 size=700x340 on=G05
2026-12-02 09:04:40 UTC  CROP  X01 X01_c01.jpg scan_box=1014,855,1252,935 size=700x235 on=G03
2026-12-02 09:07:39 UTC  APPLY  places=25 changed=6 page_sha256=1b31bab1891e598558ec04d2f8017566ff623fc2b145d7cb2467dccb47a6d5dc answers_sha256=3b918ebbe5ca3de088a062a6dc750dbe6e1b8fa20030a4e2a5d13f496495a7e0 unknown_commands=0
2026-12-02 09:07:39 UTC  DONE  all conditions hold
2026-12-02 09:53:47 UTC  DONE  all conditions hold
2026-12-02 09:55:19 UTC  DONE  all conditions hold
2026-12-02 09:55:45 UTC  DONE  all conditions hold
```

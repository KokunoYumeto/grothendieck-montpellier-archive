# How the run worked: Q58_01_58_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_01_58_033

Page: cote 58, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 09:54:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:16:26 UTC  PLACES  places=25 pictures=7 his=0 placed_by_map=26
2026-12-02 09:18:52 UTC  CROP  P01 P01_c01.jpg scan_box=91,160,233,275 size=700x567 on=page.jpg
2026-12-02 09:18:52 UTC  CROP  P02 P02_c01.jpg scan_box=164,160,482,264 size=700x229 on=page.jpg
2026-12-02 09:18:52 UTC  CROP  P03 P03_c01.jpg scan_box=263,240,359,303 size=700x459
2026-12-02 09:18:53 UTC  CROP  P05 P05_c01.jpg scan_box=1101,398,1581,468 size=700x102
2026-12-02 09:18:53 UTC  CROP  P06 P06_c01.jpg scan_box=577,483,804,547 size=700x197
2026-12-02 09:18:53 UTC  CROP  P07 P07_c01.jpg scan_box=383,594,466,652 size=700x489
2026-12-02 09:18:53 UTC  CROP  P07 P07_c02.jpg scan_box=656,564,1371,651 size=700x85
2026-12-02 09:18:53 UTC  CROP  P08 P08_c01.jpg scan_box=1052,639,1672,739 size=700x113
2026-12-02 09:18:53 UTC  CROP  P09 P09_c01.jpg scan_box=1306,717,1669,827 size=700x212 on=G03
2026-12-02 09:18:54 UTC  CROP  P10 P10_c01.jpg scan_box=321,830,1105,951 size=700x108
2026-12-02 09:18:54 UTC  CROP  P13 P13_c01.jpg scan_box=1362,986,1666,1068 size=700x189 on=G04
2026-12-02 09:18:54 UTC  CROP  P15 P15_c01.jpg scan_box=1379,1021,1591,1100 size=700x261
2026-12-02 09:18:54 UTC  CROP  P16 P16_c01.jpg scan_box=952,1079,1401,1152 size=700x114
2026-12-02 09:18:54 UTC  CROP  P17 P17_c01.jpg scan_box=1013,1120,1629,1195 size=700x85
2026-12-02 09:18:54 UTC  CROP  P18 P18_c01.jpg scan_box=1501,1147,1640,1196 size=700x247
2026-12-02 09:18:54 UTC  CROP  P19 P19_c01.jpg scan_box=468,1236,551,1324 size=660x700
2026-12-02 09:18:55 UTC  CROP  P21 P21_c01.jpg scan_box=1204,1220,1361,1301 size=700x361
2026-12-02 09:18:55 UTC  CROP  P22 P22_c01.jpg scan_box=346,1318,701,1398 size=700x158
2026-12-02 09:18:55 UTC  CROP  P23 P23_c01.jpg scan_box=1325,1277,1449,1358 size=700x457
2026-12-02 09:18:55 UTC  CROP  P24 P24_c01.jpg scan_box=1095,1589,1344,1666 size=700x216
2026-12-02 09:18:55 UTC  CROP  P25 P25_c01.jpg scan_box=1405,1573,1634,1654 size=700x248
2026-12-02 09:18:55 UTC  CROP  P26 P26_c01.jpg scan_box=623,1692,983,1859 size=700x325
2026-12-02 09:18:55 UTC  CROP  P26 P26_c02.jpg scan_box=324,1856,588,1947 size=700x241
2026-12-02 09:18:56 UTC  CROP  P27 P27_c01.jpg scan_box=15,1657,336,1986 size=683x700 on=page.jpg
2026-12-02 09:18:56 UTC  CROP  P29 P29_c01.jpg scan_box=25,1109,329,1364 size=700x587
2026-12-02 09:18:56 UTC  CROP  P30 P30_c01.jpg scan_box=22,1386,400,1682 size=700x548
2026-12-02 09:18:56 UTC  CROP  P31 P31_c01.jpg scan_box=15,1661,336,1986 size=691x700 on=page.jpg
2026-12-02 09:20:45 UTC  READINGS  places=25 letters=48 seen_sha256=18bf8d80c0f423267d4ace7eff7fe420b3e6933ea749c45b348627d90795e53f
2026-12-02 09:23:33 UTC  CROP  P16 P16_c02.jpg scan_box=282,1073,585,1173 size=700x231 on=page.jpg
2026-12-02 09:23:34 UTC  CROP  P30 P30_c02.jpg scan_box=172,1377,300,1480 size=700x563 on=M01
2026-12-02 09:26:48 UTC  APPLY  places=25 changed=14 page_sha256=09bc3b38cc0a8f6efaa150467e5f713002642caae1fc1ddf461825556cc59b61 answers_sha256=1caabaa69e63b032493b603ed97b4222bbba05af07cfc6597b35dfb465bccd8f unknown_commands=0
2026-12-02 09:26:48 UTC  DONE  all conditions hold
2026-12-02 09:51:20 UTC  APPLY  places=25 changed=14 page_sha256=491ebfa920d4d629b9782d73c4858a4916b75ebb0c65d8abad2ae09e515b6b1f answers_sha256=1642abcb2d1ed979116bea74b7db6db067fc27d2a9a7c2cbf72a61e3d9338514 unknown_commands=0
2026-12-02 09:51:20 UTC  DONE  all conditions hold
2026-12-02 09:52:56 UTC  APPLY  places=25 changed=14 page_sha256=491ebfa920d4d629b9782d73c4858a4916b75ebb0c65d8abad2ae09e515b6b1f answers_sha256=1642abcb2d1ed979116bea74b7db6db067fc27d2a9a7c2cbf72a61e3d9338514 unknown_commands=0
2026-12-02 09:52:56 UTC  DONE  all conditions hold
2026-12-02 09:54:07 UTC  DONE  all conditions hold
```

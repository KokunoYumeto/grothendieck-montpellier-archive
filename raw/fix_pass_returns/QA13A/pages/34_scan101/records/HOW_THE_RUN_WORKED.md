# How the run worked: QA13A_34_101

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run QA13A_34_101

Page: cote 34, scan 101. Written by tools/done.py from out/progress.log, 2026-12-01 12:50:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| SKELETON | 6 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 19 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 12:09:49 UTC  PLACES  places=29 pictures=4 his=0 placed_by_map=29
2026-12-01 12:10:37 UTC  CROP  P02 P02_c01.jpg scan_box=481,128,653,210 size=700x334
2026-12-01 12:10:37 UTC  CROP  P04 P04_c01.jpg scan_box=1096,240,1316,309 size=700x220
2026-12-01 12:10:37 UTC  CROP  P05 P05_c01.jpg scan_box=1342,267,1589,340 size=700x207
2026-12-01 12:10:38 UTC  CROP  P07 P07_c01.jpg scan_box=297,443,595,522 size=700x186
2026-12-01 12:10:38 UTC  CROP  P09 P09_c01.jpg scan_box=1199,447,1273,504 size=700x539
2026-12-01 12:10:38 UTC  CROP  P10 P10_c01.jpg scan_box=1068,537,1175,596 size=700x386
2026-12-01 12:10:38 UTC  CROP  P11 P11_c01.jpg scan_box=737,623,1007,692 size=700x179
2026-12-01 12:10:38 UTC  CROP  P14 P14_c01.jpg scan_box=305,846,419,898 size=700x319
2026-12-01 12:10:38 UTC  CROP  P15 P15_c01.jpg scan_box=865,820,1051,878 size=700x218
2026-12-01 12:10:38 UTC  CROP  P16 P16_c01.jpg scan_box=288,949,646,1038 size=700x174
2026-12-01 12:10:48 UTC  CROP  P17 P17_c01.jpg scan_box=888,952,979,1036 size=700x646
2026-12-01 12:10:48 UTC  CROP  P18 P18_c01.jpg scan_box=303,1043,1070,1120 size=700x70
2026-12-01 12:10:48 UTC  CROP  P19 P19_c01.jpg scan_box=288,1212,352,1279 size=669x700
2026-12-01 12:10:48 UTC  CROP  P20 P20_c01.jpg scan_box=539,1202,790,1274 size=700x201
2026-12-01 12:10:48 UTC  CROP  P21 P21_c01.jpg scan_box=959,1184,1061,1248 size=700x439
2026-12-01 12:10:48 UTC  CROP  P24 P24_c01.jpg scan_box=876,1402,959,1464 size=700x523
2026-12-01 12:10:48 UTC  CROP  P26 P26_c01.jpg scan_box=1077,1487,1422,1551 size=700x130
2026-12-01 12:10:48 UTC  CROP  P28 P28_c01.jpg scan_box=306,1689,424,1750 size=700x362
2026-12-01 12:10:49 UTC  CROP  P29 P29_c01.jpg scan_box=1116,1681,1297,1747 size=700x255
2026-12-01 12:11:30 UTC  READINGS  places=29 letters=48 seen_sha256=be11ceaff1399bec9b767a24ec3a8d192eb1ee3ccb773643c5a7ddeba52b378b
2026-12-01 12:12:04 UTC  CROP  P18 P18_c02.jpg scan_box=1080,913,1522,1006 size=700x147
2026-12-01 12:12:04 UTC  CROP  P25 P25_c01.jpg scan_box=1248,1395,1421,1457 size=700x251
2026-12-01 12:12:04 UTC  CROP  P29 P29_c02.jpg scan_box=1386,1676,1567,1752 size=700x294
2026-12-01 12:12:04 UTC  CROP  P07 P07_c02.jpg scan_box=493,451,595,517 size=700x453
2026-12-01 12:13:01 UTC  APPLY  places=29 changed=12 page_sha256=24f86a54583177183495483f3d5cac4fa74d65d73a601bbf7c5f5905c92e3af3 answers_sha256=8a2eaa3dbd79037c25455aecbe328bbf299d7fc99e1450611e1938895f2cab8b unknown_commands=0
2026-12-01 12:13:15 UTC  DONE  all conditions hold
2026-12-01 12:44:41 UTC  DONE  all conditions hold
2026-12-01 12:49:52 UTC  APPLY  places=29 changed=12 page_sha256=24f86a54583177183495483f3d5cac4fa74d65d73a601bbf7c5f5905c92e3af3 answers_sha256=ce713381d16a84698c27072c1bfa676b77cc42020f1670961cfc6d260917b421 unknown_commands=0
2026-12-01 12:49:53 UTC  DONE  all conditions hold
2026-12-01 12:50:11 UTC  DONE  all conditions hold
```

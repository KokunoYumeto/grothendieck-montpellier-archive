# How the run worked: Q83_04_83_201

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_04_83_201

Page: cote 83, scan 201. Written by tools/done.py from out/progress.log, 2026-12-02 13:26:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 6 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:07:11 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=18
2026-12-02 13:08:28 UTC  CROP  P01 P01_c01.jpg scan_box=363,73,708,250 size=700x359
2026-12-02 13:08:28 UTC  CROP  P01 P01_c02.jpg scan_box=1115,101,1628,193 size=700x126
2026-12-02 13:08:29 UTC  CROP  P02 P02_c01.jpg scan_box=1212,218,1663,304 size=700x133
2026-12-02 13:08:29 UTC  CROP  P08 P08_c01.jpg scan_box=265,548,332,611 size=700x658 on=G01
2026-12-02 13:08:29 UTC  CROP  P12 P12_c01.jpg scan_box=321,516,387,583 size=690x700 on=G01
2026-12-02 13:08:29 UTC  CROP  P13 P13_c01.jpg scan_box=556,542,1004,635 size=700x145
2026-12-02 13:08:30 UTC  CROP  P14 P14_c01.jpg scan_box=764,694,1079,883 size=700x420
2026-12-02 13:08:30 UTC  CROP  P14 P14_c02.jpg scan_box=1164,673,1608,870 size=700x311
2026-12-02 13:08:30 UTC  CROP  P15 P15_c01.jpg scan_box=1046,872,1581,983 size=700x145
2026-12-02 13:08:30 UTC  CROP  P16 P16_c01.jpg scan_box=151,965,483,1307 size=680x700
2026-12-02 13:08:30 UTC  CROP  P17 P17_c01.jpg scan_box=607,1008,1312,1139 size=700x130
2026-12-02 13:08:30 UTC  CROP  P17 P17_c02.jpg scan_box=765,1163,1516,1314 size=700x141
2026-12-02 13:08:31 UTC  CROP  P18 P18_c01.jpg scan_box=115,1450,542,1577 size=700x208
2026-12-02 13:08:31 UTC  CROP  P18 P18_c02.jpg scan_box=131,1587,542,1687 size=700x170
2026-12-02 13:08:31 UTC  CROP  P20 P20_c01.jpg scan_box=1067,1619,1583,1756 size=700x186
2026-12-02 13:08:31 UTC  CROP  P22 P22_c01.jpg scan_box=787,1816,1101,1920 size=700x232
2026-12-02 13:08:31 UTC  CROP  P24 P24_c01.jpg scan_box=140,1781,594,2097 size=700x487
2026-12-02 13:08:32 UTC  CROP  P26 P26_c01.jpg scan_box=528,2168,890,2271 size=700x199
2026-12-02 13:08:32 UTC  CROP  P28 P28_c01.jpg scan_box=1185,2246,1546,2329 size=700x161
2026-12-02 13:09:17 UTC  CROP  P28 P28_c02.jpg scan_box=1019,2255,1363,2334 size=700x161
2026-12-02 13:09:17 UTC  CROP  P18 P18_c03.jpg scan_box=345,1587,511,1668 size=700x342
2026-12-02 13:09:17 UTC  CROP  P17 P17_c03.jpg scan_box=1128,1176,1230,1265 size=700x611
2026-12-02 13:09:18 UTC  CROP  P14 P14_c03.jpg scan_box=1166,786,1480,867 size=700x181
2026-12-02 13:10:26 UTC  READINGS  places=20 letters=40 seen_sha256=be7bed800dd2230a4ec27999f2e5608537ddcb1f83bd4487ac318be6dbb31c25
2026-12-02 13:11:58 UTC  CROP  P17 P17_c04.jpg scan_box=1129,1195,1171,1262 size=439x700
2026-12-02 13:11:58 UTC  CROP  P17 P17_c05.jpg scan_box=711,1023,838,1134 size=700x612
2026-12-02 13:11:59 UTC  CROP  P18 P18_c04.jpg scan_box=449,1583,552,1668 size=700x578
2026-12-02 13:11:59 UTC  CROP  P26 P26_c02.jpg scan_box=883,2154,1249,2230 size=700x145
2026-12-02 13:14:05 UTC  APPLY  places=20 changed=7 page_sha256=f79572443a71147528d80f4068a36fc38af3d1be3e7160b64652e2471ce59763 answers_sha256=3f889362507053e118ce6ea3bd2baaaaf69c32d912f7ecd58858cb161439b9ad unknown_commands=0
2026-12-02 13:14:05 UTC  DONE  all conditions hold
2026-12-02 13:26:17 UTC  DONE  all conditions hold
```

# How the run worked: Q29_18_29_117

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_18_29_117

Page: cote 29, scan 117. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:57:25 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=46
2026-12-03 15:58:50 UTC  CROP  P02 P02_c01.jpg scan_box=926,250,1012,319 size=700x562
2026-12-03 15:58:50 UTC  CROP  P11 P11_c01.jpg scan_box=538,449,752,534 size=700x278
2026-12-03 15:58:51 UTC  CROP  P18 P18_c01.jpg scan_box=1288,681,1464,739 size=700x231
2026-12-03 15:58:52 UTC  CROP  P20 P20_c01.jpg scan_box=914,758,1093,816 size=700x227
2026-12-03 15:58:52 UTC  CROP  P24 P24_c01.jpg scan_box=771,886,854,952 size=700x557
2026-12-03 15:58:53 UTC  CROP  P30 P30_c01.jpg scan_box=309,1028,531,1098 size=700x221
2026-12-03 15:58:53 UTC  CROP  P31 P31_c01.jpg scan_box=697,1026,828,1092 size=700x353
2026-12-03 15:58:54 UTC  CROP  P33 P33_c01.jpg scan_box=955,1030,1022,1095 size=700x679
2026-12-03 15:58:55 UTC  CROP  P35 P35_c01.jpg scan_box=578,1231,765,1327 size=700x359
2026-12-03 15:58:56 UTC  CROP  P40 P40_c01.jpg scan_box=472,1535,578,1603 size=700x449
2026-12-03 15:58:57 UTC  CROP  P44 P44_c01.jpg scan_box=1194,1672,1391,1736 size=700x227
2026-12-03 15:58:58 UTC  CROP  P27 P27_c01.jpg scan_box=527,961,591,1023 size=700x678 on=G03
2026-12-03 15:59:44 UTC  READINGS  places=11 letters=22 seen_sha256=dba203c01054ee6dfb7746a9d0bb2a270a956a42537552230ac387990a264603
2026-12-03 16:01:14 UTC  CROP  X01 X01_c01.jpg scan_box=1191,620,1275,677 size=700x475 on=G02
2026-12-03 16:01:15 UTC  CROP  X02 X02_c01.jpg scan_box=1426,603,1497,665 size=700x611 on=G02
2026-12-03 16:01:15 UTC  CROP  X03 X03_c01.jpg scan_box=564,750,649,821 size=700x585 on=G02
2026-12-03 16:01:15 UTC  CROP  X04 X04_c01.jpg scan_box=1068,1245,1164,1317 size=700x525 on=G04
2026-12-03 16:01:16 UTC  CROP  X05 X05_c01.jpg scan_box=545,1807,606,1876 size=619x700 on=G06
2026-12-03 16:01:16 UTC  CROP  X06 X06_c01.jpg scan_box=659,1804,719,1877 size=575x700 on=G06
2026-12-03 16:02:47 UTC  APPLY  places=11 changed=10 page_sha256=0dab01e8f54bf0d89f47c13a60436f6df3551c255bdbceb80cc67f49617220f1 answers_sha256=bded483ba9da34906e0b7c59c1f250ecd93e8a55a1ee12733198bb6994554f81 unknown_commands=0
2026-12-03 16:02:47 UTC  DONE  all conditions hold
```

# How the run worked: Q1_43_1_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_43_1_044

Page: cote 1, scan 44. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 2 |
| open | 10 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 12 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 17 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 14 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:42:44 UTC  PLACES  places=28 pictures=7 his=1 placed_by_map=32
2026-12-02 08:44:08 UTC  CROP  P01 P01_c01.jpg scan_box=380,18,644,79 size=700x162
2026-12-02 08:44:08 UTC  CROP  P03 P03_c01.jpg scan_box=960,72,1344,151 size=700x144
2026-12-02 08:44:09 UTC  CROP  P04 P04_c01.jpg scan_box=1372,190,1636,261 size=700x188
2026-12-02 08:44:09 UTC  CROP  P05 P05_c01.jpg scan_box=1079,254,1174,327 size=700x538
2026-12-02 08:44:09 UTC  CROP  P06 P06_c01.jpg scan_box=1381,247,1550,338 size=700x377
2026-12-02 08:44:09 UTC  CROP  P09 P09_c01.jpg scan_box=1341,505,1619,581 size=700x191
2026-12-02 08:44:09 UTC  CROP  P10 P10_c01.jpg scan_box=291,496,675,586 size=700x164
2026-12-02 08:44:10 UTC  CROP  P11 P11_c01.jpg scan_box=691,519,911,599 size=700x255
2026-12-02 08:44:10 UTC  CROP  P12 P12_c01.jpg scan_box=922,562,1439,642 size=700x108
2026-12-02 08:44:10 UTC  CROP  P13 P13_c01.jpg scan_box=709,652,1267,724 size=700x90
2026-12-02 08:44:10 UTC  CROP  P14 P14_c01.jpg scan_box=1038,711,1192,770 size=700x268
2026-12-02 08:44:10 UTC  CROP  P16 P16_c01.jpg scan_box=790,820,974,884 size=700x243
2026-12-02 08:44:10 UTC  CROP  P17 P17_c01.jpg scan_box=300,883,580,963 size=700x200
2026-12-02 08:44:11 UTC  CROP  P18 P18_c01.jpg scan_box=595,899,1160,972 size=700x90
2026-12-02 08:44:11 UTC  CROP  P19 P19_c01.jpg scan_box=729,1044,896,1132 size=700x369
2026-12-02 08:44:11 UTC  CROP  P20 P20_c01.jpg scan_box=678,1124,1059,1171 size=700x86
2026-12-02 08:44:11 UTC  CROP  P21 P21_c01.jpg scan_box=251,1316,714,1436 size=700x181
2026-12-02 08:44:11 UTC  CROP  P22 P22_c01.jpg scan_box=310,1433,567,1490 size=700x155
2026-12-02 08:44:11 UTC  CROP  P23 P23_c01.jpg scan_box=351,1467,628,1531 size=700x162
2026-12-02 08:44:12 UTC  CROP  P24 P24_c01.jpg scan_box=950,1475,1148,1537 size=700x219
2026-12-02 08:44:12 UTC  CROP  P26 P26_c01.jpg scan_box=972,1703,1228,1759 size=700x153
2026-12-02 08:44:12 UTC  CROP  P29 P29_c01.jpg scan_box=1168,1766,1261,1838 size=700x542
2026-12-02 08:44:12 UTC  CROP  P31 P31_c01.jpg scan_box=1151,1925,1230,1999 size=700x656
2026-12-02 08:44:12 UTC  CROP  P32 P32_c01.jpg scan_box=439,2003,934,2129 size=700x178
2026-12-02 08:44:12 UTC  CROP  P33 P33_c01.jpg scan_box=19,989,470,1383 size=700x612
2026-12-02 08:44:13 UTC  CROP  P34 P34_c01.jpg scan_box=45,1207,458,1475 size=700x454
2026-12-02 08:47:11 UTC  READINGS  places=28 letters=55 seen_sha256=226a12a37ef726497f154cec9fdfae74bc43728e72446e790a4f74b0d8fa756e
2026-12-02 08:47:59 UTC  CROP  P33 P33_c02.jpg scan_box=302,112,787,180 size=700x98 on=G01
2026-12-02 08:47:59 UTC  CROP  P33 P33_c03.jpg scan_box=727,118,1229,185 size=700x93 on=G01
2026-12-02 08:47:59 UTC  CROP  P34 P34_c02.jpg scan_box=11,966,508,1478 size=679x700 on=page.jpg
2026-12-02 08:48:00 UTC  CROP  P19 P19_c02.jpg scan_box=277,1056,462,1128 size=700x272 on=G04
2026-12-02 08:48:00 UTC  CROP  X01 X01_c01.jpg scan_box=867,181,1049,249 size=700x262 on=G01
2026-12-02 08:48:00 UTC  CROP  X02 X02_c01.jpg scan_box=779,732,1045,810 size=700x205 on=G03
2026-12-02 08:49:01 UTC  CROP  P35 P35_c01.jpg scan_box=57,1524,264,1689 size=700x558 on=page.jpg
2026-12-02 08:53:57 UTC  APPLY  places=28 changed=16 page_sha256=320b66e22db637de6d382b017b175c6d3d7759eb62f26fced249b5bfb49d99cc answers_sha256=0d40e27e7f699ebbe0f971426723a2a6f18e1ed63a092a6defe746d8030dbac3 unknown_commands=0
2026-12-02 08:53:57 UTC  DONE  all conditions hold
2026-12-02 08:56:21 UTC  APPLY  places=28 changed=16 page_sha256=320b66e22db637de6d382b017b175c6d3d7759eb62f26fced249b5bfb49d99cc answers_sha256=0d40e27e7f699ebbe0f971426723a2a6f18e1ed63a092a6defe746d8030dbac3 unknown_commands=0
2026-12-02 08:56:21 UTC  DONE  all conditions hold
2026-12-02 09:01:28 UTC  DONE  all conditions hold
```

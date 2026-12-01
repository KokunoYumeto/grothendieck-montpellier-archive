# How the run worked: FIXA88_77_147

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA88_77_147

Page: cote 77, scan 147. Written by tools/done.py from out/progress.log, 2026-12-01 11:20:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:52:17 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=0
2026-12-01 10:52:34 UTC  CROP  P02 P02_c01.jpg scan_box=703,154,1158,261 size=700x165
2026-12-01 10:52:34 UTC  CROP  P03 P03_c01.jpg scan_box=860,213,1157,304 size=700x214
2026-12-01 10:52:34 UTC  CROP  P05 P05_c01.jpg scan_box=585,367,822,471 size=700x307 on=G01
2026-12-01 10:52:34 UTC  CROP  P05 P05_c02.jpg scan_box=772,357,1033,457 size=700x268 on=G01
2026-12-01 10:52:34 UTC  CROP  P06 P06_c01.jpg scan_box=755,459,983,615 size=700x479 on=page.jpg
2026-12-01 10:52:34 UTC  CROP  P07 P07_c01.jpg scan_box=1476,508,1607,590 size=700x438
2026-12-01 10:52:44 UTC  CROP  P06 P06_c02.jpg scan_box=1002,455,1143,583 size=700x635 on=page.jpg
2026-12-01 10:52:44 UTC  CROP  P08 P08_c01.jpg scan_box=607,708,851,774 size=700x189
2026-12-01 10:52:44 UTC  CROP  P09 P09_c01.jpg scan_box=952,829,1074,920 size=700x522
2026-12-01 10:52:45 UTC  CROP  P10 P10_c01.jpg scan_box=613,968,856,1061 size=700x268
2026-12-01 10:52:45 UTC  CROP  P10 P10_c02.jpg scan_box=896,967,1147,1059 size=700x257
2026-12-01 10:52:45 UTC  CROP  P11 P11_c01.jpg scan_box=599,1050,1159,1214 size=700x205 on=page.jpg
2026-12-01 10:52:45 UTC  CROP  P12 P12_c01.jpg scan_box=455,1242,1063,1458 size=700x249 on=page.jpg
2026-12-01 10:52:54 UTC  CROP  P11 P11_c02.jpg scan_box=990,1034,1530,1167 size=700x172 on=page.jpg
2026-12-01 10:52:54 UTC  CROP  P12 P12_c02.jpg scan_box=990,1262,1470,1390 size=700x187 on=page.jpg
2026-12-01 10:52:54 UTC  CROP  P13 P13_c01.jpg scan_box=1014,1406,1454,1530 size=700x197 on=page.jpg
2026-12-01 10:52:55 UTC  CROP  P13 P13_c02.jpg scan_box=535,1502,1051,1626 size=700x168 on=page.jpg
2026-12-01 10:52:55 UTC  CROP  P13 P13_c03.jpg scan_box=1006,1474,1410,1634 size=700x277 on=page.jpg
2026-12-01 10:52:55 UTC  CROP  P14 P14_c01.jpg scan_box=613,1862,1014,1978 size=700x202
2026-12-01 10:52:55 UTC  CROP  P14 P14_c02.jpg scan_box=1155,1856,1476,1969 size=700x246
2026-12-01 10:53:05 UTC  CROP  P14 P14_c03.jpg scan_box=1006,1870,1156,1974 size=700x485
2026-12-01 10:53:05 UTC  CROP  P15 P15_c01.jpg scan_box=423,2073,919,2209 size=700x192 on=page.jpg
2026-12-01 10:53:05 UTC  CROP  P15 P15_c02.jpg scan_box=886,2077,1298,2209 size=700x224 on=page.jpg
2026-12-01 10:53:05 UTC  CROP  P15 P15_c03.jpg scan_box=1222,2085,1686,2221 size=700x205 on=page.jpg
2026-12-01 10:53:05 UTC  CROP  P15 P15_c04.jpg scan_box=639,2197,1039,2325 size=700x224 on=page.jpg
2026-12-01 10:53:05 UTC  CROP  P13 P13_c04.jpg scan_box=231,1741,711,1870 size=700x188 on=page.jpg
2026-12-01 10:53:27 UTC  READINGS  places=15 letters=24 seen_sha256=01c39a5f0455e05a0b3fcf3676a2919f46ef91d60f30dff6489e96155dbb01fa
2026-12-01 10:53:43 UTC  CROP  P12 P12_c03.jpg scan_box=764,1312,889,1370 size=700x325
2026-12-01 10:53:44 UTC  CROP  P12 P12_c04.jpg scan_box=924,1305,1065,1371 size=700x328
2026-12-01 10:53:44 UTC  CROP  P13 P13_c05.jpg scan_box=619,1585,823,1706 size=700x415 on=page.jpg
2026-12-01 10:53:44 UTC  CROP  P03 P03_c02.jpg scan_box=1007,208,1150,293 size=700x416
2026-12-01 10:54:16 UTC  APPLY  places=15 changed=2 page_sha256=22d8c6f9490aabb18713078311fb4110cc2976cbb00a0eb162320d034902f02f answers_sha256=2a9346fe7730e72f7bc410faa4da9dfb31a826e2d03c9a6fb6720c6ffc95520b unknown_commands=0
2026-12-01 10:54:16 UTC  DONE  all conditions hold
2026-12-01 11:20:38 UTC  DONE  all conditions hold
```

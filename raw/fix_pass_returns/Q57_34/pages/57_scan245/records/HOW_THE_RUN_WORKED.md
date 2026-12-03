# How the run worked: Q57_34_57_245

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_34_57_245

Page: cote 57, scan 245. Written by tools/done.py from out/progress.log, 2026-12-03 15:22:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:16:54 UTC  PLACES  places=20 pictures=3 his=0 placed_by_map=25
2026-12-03 15:18:03 UTC  CROP  P01 P01_c01.jpg scan_box=823,91,1309,169 size=700x112
2026-12-03 15:18:03 UTC  CROP  P03 P03_c01.jpg scan_box=880,271,1414,355 size=700x110
2026-12-03 15:18:03 UTC  CROP  P04 P04_c01.jpg scan_box=325,342,825,463 size=700x169
2026-12-03 15:18:04 UTC  CROP  P05 P05_c01.jpg scan_box=512,455,841,570 size=700x245
2026-12-03 15:18:04 UTC  CROP  P06 P06_c01.jpg scan_box=349,583,443,668 size=700x633
2026-12-03 15:18:04 UTC  CROP  P07 P07_c01.jpg scan_box=574,575,811,690 size=700x340
2026-12-03 15:18:05 UTC  CROP  P08 P08_c01.jpg scan_box=820,578,1125,670 size=700x211
2026-12-03 15:18:05 UTC  CROP  P10 P10_c01.jpg scan_box=1094,692,1366,796 size=700x268
2026-12-03 15:18:05 UTC  CROP  P12 P12_c01.jpg scan_box=511,1011,605,1066 size=700x410
2026-12-03 15:18:05 UTC  CROP  P14 P14_c01.jpg scan_box=815,1104,993,1172 size=700x267
2026-12-03 15:18:06 UTC  CROP  P15 P15_c01.jpg scan_box=1065,1101,1495,1177 size=700x124
2026-12-03 15:18:06 UTC  CROP  P16 P16_c01.jpg scan_box=644,1183,822,1276 size=700x366
2026-12-03 15:18:06 UTC  CROP  P17 P17_c01.jpg scan_box=1337,1234,1467,1322 size=700x474
2026-12-03 15:18:07 UTC  CROP  P18 P18_c01.jpg scan_box=573,1302,820,1375 size=700x207
2026-12-03 15:18:07 UTC  CROP  P19 P19_c01.jpg scan_box=1364,1330,1511,1413 size=700x395
2026-12-03 15:18:07 UTC  CROP  P20 P20_c01.jpg scan_box=550,1393,773,1464 size=700x223
2026-12-03 15:18:07 UTC  CROP  P21 P21_c01.jpg scan_box=75,1544,742,1918 size=700x393
2026-12-03 15:18:08 UTC  CROP  P21 P21_c02.jpg scan_box=611,1513,941,1641 size=700x272
2026-12-03 15:18:08 UTC  CROP  P22 P22_c01.jpg scan_box=982,1724,1291,1827 size=700x233
2026-12-03 15:18:08 UTC  CROP  P23 P23_c01.jpg scan_box=987,1817,1161,1898 size=700x326
2026-12-03 15:18:08 UTC  CROP  P25 P25_c01.jpg scan_box=1417,1779,1580,1898 size=700x511
2026-12-03 15:19:49 UTC  READINGS  places=20 letters=40 seen_sha256=6444d10fbc37315063eb4cf3903e7a3a2459d8ae0ed211a7c048c0b34907bb0b
2026-12-03 15:20:56 UTC  CROP  P01 P01_c02.jpg scan_box=920,7,1159,92 size=700x249 on=page.jpg
2026-12-03 15:20:56 UTC  CROP  X01 X01_c01.jpg scan_box=743,702,910,774 size=700x302 on=G02
2026-12-03 15:22:52 UTC  APPLY  places=20 changed=9 page_sha256=1c04c3ddbcf9227eabcb1256494275b59ebc979b37b835c3a074f34cac17f2de answers_sha256=55333e5e734ca9aab7962d1a72fb9b6231d409a2b6caf9bb89fd7023f38465bb unknown_commands=0
2026-12-03 15:22:53 UTC  DONE  all conditions hold
```

# How the run worked: P79_29_79_267

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_29_79_267

Page: cote 79, scan 267. Written by tools/done.py from out/progress.log, 2026-12-02 08:33:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:15:00 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=20
2026-12-02 08:16:39 UTC  CROP  P01 P01_c01.jpg scan_box=522,108,1076,284 size=700x222
2026-12-02 08:16:39 UTC  CROP  P02 P02_c01.jpg scan_box=1042,232,1118,313 size=657x700
2026-12-02 08:16:39 UTC  CROP  P03 P03_c01.jpg scan_box=1123,241,1345,315 size=700x233
2026-12-02 08:16:39 UTC  CROP  P07 P07_c01.jpg scan_box=1341,367,1479,442 size=700x380
2026-12-02 08:16:39 UTC  CROP  P08 P08_c01.jpg scan_box=1350,405,1657,505 size=700x228
2026-12-02 08:16:39 UTC  CROP  P09 P09_c01.jpg scan_box=540,641,1080,740 size=700x128
2026-12-02 08:16:40 UTC  CROP  P09 P09_c02.jpg scan_box=1496,563,1664,643 size=700x333
2026-12-02 08:16:40 UTC  CROP  P10 P10_c01.jpg scan_box=965,795,1338,911 size=700x218
2026-12-02 08:16:40 UTC  CROP  P10 P10_c02.jpg scan_box=1338,752,1657,913 size=700x353
2026-12-02 08:16:40 UTC  CROP  P13 P13_c01.jpg scan_box=1200,981,1517,1085 size=700x230
2026-12-02 08:16:40 UTC  CROP  P14 P14_c01.jpg scan_box=377,1197,891,1317 size=700x163
2026-12-02 08:16:40 UTC  CROP  P16 P16_c01.jpg scan_box=624,1372,1025,1592 size=700x384
2026-12-02 08:16:41 UTC  CROP  P16 P16_c02.jpg scan_box=997,1356,1626,1471 size=700x128
2026-12-02 08:16:41 UTC  CROP  P17 P17_c01.jpg scan_box=486,1593,751,1785 size=700x507
2026-12-02 08:16:41 UTC  CROP  P17 P17_c02.jpg scan_box=1185,1508,1657,1746 size=700x353
2026-12-02 08:16:41 UTC  CROP  P18 P18_c01.jpg scan_box=713,1963,1217,2089 size=700x175
2026-12-02 08:16:41 UTC  CROP  P19 P19_c01.jpg scan_box=317,2176,453,2265 size=700x458
2026-12-02 08:16:41 UTC  CROP  P20 P20_c01.jpg scan_box=595,2158,990,2245 size=700x154
2026-12-02 08:16:42 UTC  CROP  P20 P20_c02.jpg scan_box=1408,2216,1641,2291 size=700x225
2026-12-02 08:18:31 UTC  CROP  P17 P17_c03.jpg scan_box=1506,1658,1626,1718 size=700x350
2026-12-02 08:19:06 UTC  READINGS  places=15 letters=29 seen_sha256=19ec7839cbb35ddd16f1b3fc5979496b10e18371ed00db045d68eef733ab9bc9
2026-12-02 08:24:43 UTC  APPLY  places=15 changed=9 page_sha256=06ecb0e68229884d4f0b7b921d94aa5cb62261c8f209ba615acaeb275cc5335e answers_sha256=7d3aff9d1b73b3a20671a76df56b9261abb7fcaacc0479ee5f11c217caf5b7b2 unknown_commands=0
2026-12-02 08:24:43 UTC  DONE  all conditions hold
2026-12-02 08:28:21 UTC  APPLY  places=15 changed=9 page_sha256=06ecb0e68229884d4f0b7b921d94aa5cb62261c8f209ba615acaeb275cc5335e answers_sha256=6f3b1efcfb22cb200e3cfd4aa44bdb83c227433bfd1115f2838cb750262483df unknown_commands=0
2026-12-02 08:28:21 UTC  DONE  all conditions hold
2026-12-02 08:30:08 UTC  DONE  all conditions hold
2026-12-02 08:33:35 UTC  DONE  all conditions hold
```

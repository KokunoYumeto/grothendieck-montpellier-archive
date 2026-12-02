# How the run worked: Q135_05_135_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_05_135_029

Page: cote 135, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 12:04:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 16 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:44:10 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=28
2026-12-02 11:45:08 UTC  CROP  P01 P01_c01.jpg scan_box=165,98,502,200 size=700x212
2026-12-02 11:45:08 UTC  CROP  P02 P02_c01.jpg scan_box=801,124,890,190 size=700x519
2026-12-02 11:45:08 UTC  CROP  P02 P02_c02.jpg scan_box=914,126,1002,185 size=700x469
2026-12-02 11:45:09 UTC  CROP  P03 P03_c01.jpg scan_box=487,214,810,284 size=700x152
2026-12-02 11:45:09 UTC  CROP  P04 P04_c01.jpg scan_box=1312,215,1430,266 size=700x303
2026-12-02 11:45:09 UTC  CROP  P05 P05_c01.jpg scan_box=884,296,1073,357 size=700x226
2026-12-02 11:45:09 UTC  CROP  P07 P07_c01.jpg scan_box=1467,524,1650,594 size=700x268
2026-12-02 11:45:09 UTC  CROP  P08 P08_c01.jpg scan_box=1317,570,1587,681 size=700x288
2026-12-02 11:45:10 UTC  CROP  P11 P11_c01.jpg scan_box=1098,1178,1182,1235 size=700x475
2026-12-02 11:45:10 UTC  CROP  P14 P14_c01.jpg scan_box=866,1255,955,1373 size=528x700
2026-12-02 11:45:10 UTC  CROP  P15 P15_c01.jpg scan_box=384,1317,660,1444 size=700x322
2026-12-02 11:45:10 UTC  CROP  P16 P16_c01.jpg scan_box=361,1473,523,1546 size=700x315
2026-12-02 11:45:11 UTC  CROP  P17 P17_c01.jpg scan_box=1082,1470,1143,1538 size=628x700
2026-12-02 11:45:11 UTC  CROP  P18 P18_c01.jpg scan_box=654,1520,1046,1619 size=700x177
2026-12-02 11:45:11 UTC  CROP  P19 P19_c01.jpg scan_box=1209,1562,1286,1624 size=700x564
2026-12-02 11:45:11 UTC  CROP  P20 P20_c01.jpg scan_box=471,1813,641,1909 size=700x395
2026-12-02 11:45:12 UTC  CROP  P21 P21_c01.jpg scan_box=1497,1930,1665,1996 size=700x275 on=G06
2026-12-02 11:45:12 UTC  CROP  P22 P22_c01.jpg scan_box=1304,2005,1568,2104 size=700x262
2026-12-02 11:45:12 UTC  CROP  P23 P23_c01.jpg scan_box=551,2093,701,2158 size=700x303
2026-12-02 11:45:13 UTC  CROP  P24 P24_c01.jpg scan_box=391,2183,638,2271 size=700x249
2026-12-02 11:45:13 UTC  CROP  P25 P25_c01.jpg scan_box=831,2146,1091,2240 size=700x253
2026-12-02 11:45:13 UTC  CROP  P26 P26_c01.jpg scan_box=1619,2210,1677,2281 size=572x700
2026-12-02 11:46:48 UTC  READINGS  places=22 letters=43 seen_sha256=efa294281d6f4331a3ff55f547f6dc1354ca4a71959c5f968498e2d854b62a51
2026-12-02 11:47:56 UTC  CROP  P05 P05_c02.jpg scan_box=1259,289,1524,349 size=700x158
2026-12-02 11:47:56 UTC  CROP  P23 P23_c02.jpg scan_box=1501,2100,1636,2168 size=700x353
2026-12-02 11:48:57 UTC  APPLY  places=22 changed=5 page_sha256=6182c128ddc1040792991aaa0f7b7bb462e0cda436964e40ab7b0dffa9adf12c answers_sha256=b83d2ad87c5322e931d626931b9e7de4e16d688131b7ebfba1ea0c0856048b6a unknown_commands=0
2026-12-02 11:48:57 UTC  DONE  all conditions hold
2026-12-02 12:04:03 UTC  DONE  all conditions hold
```

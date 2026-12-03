# How the run worked: Q156x9_02_156-9_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_02_156-9_008

Page: cote 156-9, scan 8. Written by tools/done.py from out/progress.log, 2026-12-03 09:53:14 UTC.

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
| a letter | 15 |
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 23 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:47:53 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=30
2026-12-03 09:48:47 UTC  CROP  P01 P01_c01.jpg scan_box=364,91,622,189 size=700x266
2026-12-03 09:48:47 UTC  CROP  P02 P02_c01.jpg scan_box=956,89,1424,197 size=700x162
2026-12-03 09:48:47 UTC  CROP  P03 P03_c01.jpg scan_box=1033,151,1289,232 size=700x221
2026-12-03 09:48:47 UTC  CROP  P04 P04_c01.jpg scan_box=1083,382,1183,458 size=700x532
2026-12-03 09:48:47 UTC  CROP  P04 P04_c02.jpg scan_box=911,489,1192,560 size=700x177
2026-12-03 09:48:48 UTC  CROP  P05 P05_c01.jpg scan_box=703,731,833,797 size=700x355
2026-12-03 09:48:48 UTC  CROP  P06 P06_c01.jpg scan_box=1493,693,1588,768 size=700x553
2026-12-03 09:48:48 UTC  CROP  P07 P07_c01.jpg scan_box=1246,976,1530,1077 size=700x249
2026-12-03 09:48:48 UTC  CROP  P08 P08_c01.jpg scan_box=424,1086,714,1183 size=700x234
2026-12-03 09:48:48 UTC  CROP  P10 P10_c01.jpg scan_box=1206,1224,1482,1318 size=700x238
2026-12-03 09:48:48 UTC  CROP  P12 P12_c01.jpg scan_box=373,1418,508,1501 size=700x430
2026-12-03 09:48:49 UTC  CROP  P15 P15_c01.jpg scan_box=557,1493,648,1577 size=700x646
2026-12-03 09:48:49 UTC  CROP  P17 P17_c01.jpg scan_box=1234,1554,1349,1640 size=700x523
2026-12-03 09:49:29 UTC  CROP  P04 P04_c03.jpg scan_box=1244,474,1390,583 size=700x523
2026-12-03 09:49:29 UTC  CROP  P09 P09_c01.jpg scan_box=251,1171,334,1245 size=700x624
2026-12-03 09:49:29 UTC  CROP  P11 P11_c01.jpg scan_box=1334,1312,1623,1382 size=700x170
2026-12-03 09:49:29 UTC  CROP  P18 P18_c01.jpg scan_box=223,1682,564,1762 size=700x164
2026-12-03 09:49:29 UTC  CROP  P19 P19_c01.jpg scan_box=750,1645,1060,1741 size=700x217
2026-12-03 09:49:29 UTC  CROP  P20 P20_c01.jpg scan_box=1252,1632,1471,1718 size=700x275
2026-12-03 09:49:29 UTC  CROP  P21 P21_c01.jpg scan_box=836,1714,946,1780 size=700x420
2026-12-03 09:49:30 UTC  CROP  P22 P22_c01.jpg scan_box=1378,1692,1510,1778 size=700x456
2026-12-03 09:49:30 UTC  CROP  P23 P23_c01.jpg scan_box=238,1825,540,1921 size=700x223
2026-12-03 09:49:30 UTC  CROP  P25 P25_c01.jpg scan_box=374,1915,675,1991 size=700x177
2026-12-03 09:49:30 UTC  CROP  P26 P26_c01.jpg scan_box=560,2030,744,2140 size=700x418
2026-12-03 09:49:30 UTC  CROP  P28 P28_c01.jpg scan_box=551,2167,1051,2271 size=700x146
2026-12-03 09:49:30 UTC  CROP  P29 P29_c01.jpg scan_box=1525,2180,1595,2248 size=700x680
2026-12-03 09:49:30 UTC  CROP  P30 P30_c01.jpg scan_box=1413,2231,1645,2310 size=700x238
2026-12-03 09:50:38 UTC  READINGS  places=25 letters=50 seen_sha256=046ba98f7f7321938c44cd14791e84b1ca6f52f8a5c8a053b0a908646f5c677d
2026-12-03 09:52:03 UTC  CROP  P04 P04_c04.jpg scan_box=527,364,723,467 size=700x368
2026-12-03 09:52:04 UTC  CROP  P09 P09_c02.jpg scan_box=1312,1051,1576,1131 size=700x212
2026-12-03 09:53:14 UTC  APPLY  places=25 changed=11 page_sha256=3d629cd958c3fbfc805a1e145d4ef1343f3463b54130e83f8855d9c1cd8cca00 answers_sha256=004f698f65078c08e81d326db44aa962ee377e5cf44c334330cc6e57bc83f39a unknown_commands=0
2026-12-03 09:53:14 UTC  DONE  all conditions hold
```

# How the run worked: Q10s_12_10_167

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_12_10_167

Page: cote 10, scan 167. Written by tools/done.py from out/progress.log, 2026-12-02 15:59:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 1 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:50:16 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=17
2026-12-02 15:52:02 UTC  CROP  P01 P01_c01.jpg scan_box=1282,56,1393,139 size=700x523
2026-12-02 15:52:02 UTC  CROP  P04 P04_c01.jpg scan_box=1139,402,1313,481 size=700x318
2026-12-02 15:52:02 UTC  CROP  X01 X01_c01.jpg scan_box=1229,406,1315,468 size=700x505 on=G02
2026-12-02 15:52:02 UTC  CROP  P06 P06_c01.jpg scan_box=914,562,1180,660 size=700x258
2026-12-02 15:52:02 UTC  CROP  P07 P07_c01.jpg scan_box=546,690,817,769 size=700x204
2026-12-02 15:52:02 UTC  CROP  P08 P08_c01.jpg scan_box=731,892,1431,988 size=700x96
2026-12-02 15:52:02 UTC  CROP  P09 P09_c01.jpg scan_box=406,1052,1034,1154 size=700x114
2026-12-02 15:52:03 UTC  CROP  P10 P10_c01.jpg scan_box=1436,1207,1625,1281 size=700x274
2026-12-02 15:52:03 UTC  CROP  P11 P11_c01.jpg scan_box=613,1291,917,1373 size=700x189
2026-12-02 15:52:03 UTC  CROP  P13 P13_c01.jpg scan_box=591,1373,668,1461 size=612x700
2026-12-02 15:52:03 UTC  CROP  P14 P14_c01.jpg scan_box=1324,1340,1604,1426 size=700x215
2026-12-02 15:52:03 UTC  CROP  P17 P17_c01.jpg scan_box=1379,1726,1599,1814 size=700x280
2026-12-02 15:52:03 UTC  CROP  P18 P18_c01.jpg scan_box=57,1068,412,1175 size=700x211 on=page.jpg
2026-12-02 15:52:04 UTC  CROP  P19 P19_c01.jpg scan_box=30,2049,153,2145 size=700x546 on=page.jpg
2026-12-02 15:53:09 UTC  CROP  X02 X02_c01.jpg scan_box=1421,1511,1525,1588 size=700x518 on=G04
2026-12-02 15:53:09 UTC  CROP  P17 P17_c02.jpg scan_box=1365,1702,1610,1801 size=700x283
2026-12-02 15:54:03 UTC  READINGS  places=13 letters=16 seen_sha256=bc667da625219afc9aa45abdae78f344ef63ea5cf236e1370bb8237658605855
2026-12-02 15:56:50 UTC  CROP-REFUSED  X02 used=16 cap=16
2026-12-02 15:57:16 UTC  CROP  X03 X03_c01.jpg scan_box=477,1804,973,1924 size=700x169 on=G04
2026-12-02 15:59:11 UTC  APPLY  places=13 changed=11 page_sha256=a879df90a5e9fee84af3288368fb43a9c6ce3570d3e3f1f72b72e38d8228673a answers_sha256=4b3178a74794999204d9fc97699ab2899a878b6d3c73b42c9209899e594d760d unknown_commands=0
2026-12-02 15:59:11 UTC  DONE  all conditions hold
```

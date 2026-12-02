# How the run worked: Q133_06_133_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q133_06_133_040

Page: cote 133, scan 40. Written by tools/done.py from out/progress.log, 2026-12-02 13:11:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:27:54 UTC  PLACES  places=13 pictures=2 his=0 placed_by_map=13
2026-12-02 12:30:25 UTC  CROP  P01 P01_c01.jpg scan_box=279,57,539,194 size=700x369
2026-12-02 12:30:25 UTC  CROP  P01 P01_c02.jpg scan_box=279,239,505,383 size=700x446
2026-12-02 12:30:25 UTC  CROP  P01 P01_c03.jpg scan_box=556,61,752,147 size=700x307
2026-12-02 12:30:25 UTC  CROP  P02 P02_c01.jpg scan_box=158,306,273,361 size=700x335 on=page.jpg
2026-12-02 12:30:25 UTC  CROP  P03 P03_c01.jpg scan_box=1274,168,1739,276 size=700x163
2026-12-02 12:30:26 UTC  CROP  P03 P03_c02.jpg scan_box=1742,154,2107,291 size=700x263 on=page.jpg
2026-12-02 12:30:26 UTC  CROP  P04 P04_c01.jpg scan_box=787,302,1098,470 size=700x378
2026-12-02 12:30:26 UTC  CROP  P04 P04_c02.jpg scan_box=1142,298,1550,401 size=700x177
2026-12-02 12:30:26 UTC  CROP  P05 P05_c01.jpg scan_box=415,467,679,608 size=700x374
2026-12-02 12:30:26 UTC  CROP  P06 P06_c01.jpg scan_box=1539,347,1792,735 size=456x700
2026-12-02 12:30:27 UTC  CROP  P07 P07_c01.jpg scan_box=328,659,656,906 size=700x527 on=G02
2026-12-02 12:30:27 UTC  CROP  P07 P07_c02.jpg scan_box=792,660,1128,906 size=700x512 on=G02
2026-12-02 12:30:27 UTC  CROP  P08 P08_c01.jpg scan_box=322,935,746,1192 size=700x424 on=G02
2026-12-02 12:30:27 UTC  CROP  P09 P09_c01.jpg scan_box=764,923,1167,1182 size=700x450
2026-12-02 12:30:27 UTC  CROP  P10 P10_c01.jpg scan_box=1054,488,1389,712 size=700x468 on=G01
2026-12-02 12:30:28 UTC  CROP  P11 P11_c01.jpg scan_box=1306,751,1535,877 size=700x385
2026-12-02 12:30:28 UTC  CROP  P12 P12_c01.jpg scan_box=1308,881,1768,1048 size=700x254
2026-12-02 12:30:28 UTC  CROP  P12 P12_c02.jpg scan_box=1770,883,2110,1027 size=700x296
2026-12-02 12:30:28 UTC  CROP  P13 P13_c01.jpg scan_box=1242,1065,1609,1160 size=700x181
2026-12-02 12:32:05 UTC  CROP  P01 P01_c04.jpg scan_box=470,29,542,120 size=554x700
2026-12-02 12:32:06 UTC  CROP  P06 P06_c02.jpg scan_box=1052,493,1385,706 size=700x448
2026-12-02 12:32:06 UTC  CROP  P10 P10_c02.jpg scan_box=1539,347,1792,735 size=456x700 on=G01
2026-12-02 12:32:06 UTC  CROP  P12 P12_c03.jpg scan_box=1845,866,2217,1047 size=700x341 on=page.jpg
2026-12-02 12:33:34 UTC  READINGS  places=13 letters=25 seen_sha256=5bfe056239b89e5023674e2901770fc8feeaad3be85738ff29865e2427aa06e5
2026-12-02 12:49:02 UTC  CROP  X01 X01_c01.jpg scan_box=785,296,1334,388 size=700x117 on=G01
2026-12-02 12:49:02 UTC  CROP  X02 X02_c01.jpg scan_box=487,1009,578,1087 size=700x600 on=G02
2026-12-02 12:56:45 UTC  APPLY  places=13 changed=11 page_sha256=b90ce8911b827f6458f93d3c362250cf3dd801e7b6b349e3947310bc35c2ae5f answers_sha256=345269d8b807b7447fa0d3fdb0f5d71a88b29f9e1e036484dbf1c4ee09eac130 unknown_commands=0
2026-12-02 12:56:45 UTC  DONE  all conditions hold
2026-12-02 13:10:16 UTC  APPLY  places=13 changed=11 page_sha256=4e36f8d616e05528891df9e779874b08d363455e81bcd6fe4f8fd95c4e95a62b answers_sha256=af0b58e705c66b0521360436590e3a87c47272fee74f2efebf816503c95af309 unknown_commands=0
2026-12-02 13:10:16 UTC  DONE  all conditions hold
2026-12-02 13:11:08 UTC  DONE  all conditions hold
```

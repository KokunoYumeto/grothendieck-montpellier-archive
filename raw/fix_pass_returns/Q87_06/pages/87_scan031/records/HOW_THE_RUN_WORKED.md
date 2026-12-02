# How the run worked: Q87_06_87_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_06_87_031

Page: cote 87, scan 31. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PLAIN | 2 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 12 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:03:57 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=17
2026-12-02 09:06:35 UTC  CROP  P01 P01_c01.jpg scan_box=467,52,683,132 size=700x259
2026-12-02 09:06:35 UTC  CROP  P02 P02_c01.jpg scan_box=983,26,1087,138 size=650x700
2026-12-02 09:06:35 UTC  CROP  P02 P02_c02.jpg scan_box=1215,78,1578,161 size=700x160
2026-12-02 09:06:35 UTC  CROP  P03 P03_c01.jpg scan_box=347,162,459,231 size=700x431
2026-12-02 09:06:35 UTC  CROP  P04 P04_c01.jpg scan_box=561,91,1086,191 size=700x133
2026-12-02 09:06:35 UTC  CROP  P05 P05_c01.jpg scan_box=390,211,794,289 size=700x135
2026-12-02 09:06:36 UTC  CROP  P06 P06_c01.jpg scan_box=1373,440,1418,500 size=525x700
2026-12-02 09:06:36 UTC  CROP  P07 P07_c01.jpg scan_box=662,551,763,610 size=700x409 on=G02
2026-12-02 09:06:36 UTC  CROP  P08 P08_c01.jpg scan_box=1443,513,1553,581 size=700x433
2026-12-02 09:06:36 UTC  CROP  P09 P09_c01.jpg scan_box=270,658,492,723 size=700x205
2026-12-02 09:06:36 UTC  CROP  P11 P11_c01.jpg scan_box=714,632,888,713 size=700x326
2026-12-02 09:06:36 UTC  CROP  P13 P13_c01.jpg scan_box=714,690,829,767 size=700x469
2026-12-02 09:06:37 UTC  CROP  P15 P15_c01.jpg scan_box=916,867,1174,907 size=700x109
2026-12-02 09:06:37 UTC  CROP  P16 P16_c01.jpg scan_box=1177,1206,1598,1318 size=700x186
2026-12-02 09:06:37 UTC  CROP  P17 P17_c01.jpg scan_box=1382,1239,1514,1304 size=700x345
2026-12-02 09:06:37 UTC  CROP  P18 P18_c01.jpg scan_box=1401,1347,1617,1399 size=700x169
2026-12-02 09:06:37 UTC  CROP  P19 P19_c01.jpg scan_box=1367,1492,1444,1568 size=700x691
2026-12-02 09:06:37 UTC  CROP  P20 P20_c01.jpg scan_box=1214,1652,1370,1713 size=700x274
2026-12-02 09:07:55 UTC  READINGS  places=19 letters=38 seen_sha256=bb5edeb2424fa3a16fc667921b023e1cfebaac57ef846a86d6f0b002f46072c1
2026-12-02 09:11:23 UTC  APPLY  places=19 changed=4 page_sha256=20923aa676ec0486de69829b66cd730834762ba0db2c2ed282420bbe81ef92c3 answers_sha256=fd554b614336bee26d91089a36b81bc6e3d38b88217690fad760fe6e3fe0a0ca unknown_commands=0
2026-12-02 09:11:24 UTC  DONE  all conditions hold
2026-12-02 09:48:36 UTC  DONE  all conditions hold
```

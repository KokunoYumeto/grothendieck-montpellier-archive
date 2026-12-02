# How the run worked: Q125_01_125_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q125_01_125_007

Page: cote 125, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 12:17:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 17 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:01:58 UTC  PLACES  places=24 pictures=6 his=0 placed_by_map=46
2026-12-02 12:04:05 UTC  CROP  P01 P01_c01.jpg scan_box=615,199,891,265 size=700x167
2026-12-02 12:04:06 UTC  CROP  P02 P02_c01.jpg scan_box=872,338,1070,425 size=700x308
2026-12-02 12:04:06 UTC  CROP  P05 P05_c01.jpg scan_box=575,478,676,554 size=700x527
2026-12-02 12:04:06 UTC  CROP  P06 P06_c01.jpg scan_box=1241,471,1376,564 size=700x482
2026-12-02 12:04:07 UTC  CROP  P07 P07_c01.jpg scan_box=1403,536,1614,602 size=700x219
2026-12-02 12:04:07 UTC  CROP  P08 P08_c01.jpg scan_box=839,665,1146,748 size=700x189
2026-12-02 12:04:07 UTC  CROP  P09 P09_c01.jpg scan_box=283,886,688,948 size=700x107
2026-12-02 12:04:08 UTC  CROP  P10 P10_c01.jpg scan_box=729,853,1057,944 size=700x194
2026-12-02 12:04:08 UTC  CROP  P10 P10_c02.jpg scan_box=1130,877,1434,933 size=700x129
2026-12-02 12:04:08 UTC  CROP  P12 P12_c01.jpg scan_box=954,996,1049,1085 size=700x656
2026-12-02 12:04:09 UTC  CROP  P13 P13_c01.jpg scan_box=715,1079,1134,1148 size=700x115
2026-12-02 12:04:09 UTC  CROP  P15 P15_c01.jpg scan_box=1232,1142,1329,1217 size=700x541
2026-12-02 12:04:09 UTC  CROP  P17 P17_c01.jpg scan_box=583,1342,1115,1422 size=700x105
2026-12-02 12:04:10 UTC  CROP  P19 P19_c01.jpg scan_box=1423,1337,1500,1398 size=700x555
2026-12-02 12:04:10 UTC  CROP  P20 P20_c01.jpg scan_box=1494,1332,1689,1411 size=700x284
2026-12-02 12:04:10 UTC  CROP  P26 P26_c01.jpg scan_box=297,1627,1128,1691 size=700x54
2026-12-02 12:04:10 UTC  CROP  P29 P29_c01.jpg scan_box=1570,1598,1719,1694 size=700x451
2026-12-02 12:04:11 UTC  CROP  P31 P31_c01.jpg scan_box=1200,1678,1318,1762 size=700x498
2026-12-02 12:04:11 UTC  CROP  P32 P32_c01.jpg scan_box=1296,1679,1382,1762 size=700x676
2026-12-02 12:04:11 UTC  CROP  P38 P38_c01.jpg scan_box=298,1828,520,1903 size=700x236
2026-12-02 12:04:11 UTC  CROP  P40 P40_c01.jpg scan_box=1517,1793,1704,1901 size=700x404
2026-12-02 12:04:12 UTC  CROP  P42 P42_c01.jpg scan_box=1571,1884,1720,1948 size=700x301
2026-12-02 12:04:12 UTC  CROP  P44 P44_c01.jpg scan_box=853,2011,1168,2100 size=700x198
2026-12-02 12:05:40 UTC  READINGS  places=24 letters=46 seen_sha256=0f3787d8661f6037ba4e9659df35c7f210303f96fb50caed1faeb2ef63829e64
2026-12-02 12:08:16 UTC  CROP  P10 P10_c03.jpg scan_box=1520,877,1716,971 size=700x336 on=page.jpg
2026-12-02 12:08:16 UTC  CROP  P26 P26_c02.jpg scan_box=298,1634,578,1689 size=700x138
2026-12-02 12:08:16 UTC  CROP  P26 P26_c03.jpg scan_box=574,1629,1135,1692 size=700x79
2026-12-02 12:08:17 UTC  CROP  X01 X01_c01.jpg scan_box=301,1674,648,1767 size=700x188 on=G05
2026-12-02 12:08:17 UTC  CROP  P05 P05_c02.jpg scan_box=607,504,668,550 size=700x528
2026-12-02 12:08:17 UTC  CROP  P40 P40_c02.jpg scan_box=984,1842,1098,1905 size=700x387
2026-12-02 12:08:17 UTC  CROP  P32 P32_c02.jpg scan_box=1354,1681,1485,1755 size=700x395
2026-12-02 12:10:58 UTC  APPLY  places=24 changed=5 page_sha256=3522ce93d9c71804dd90a3ebf741444c3ea0814f4bf881bed66371608dced3c5 answers_sha256=d10b26000683b2b16bb848f87910302ba15809435aebf6ac185cc789042c2701 unknown_commands=0
2026-12-02 12:10:59 UTC  DONE  all conditions hold
2026-12-02 12:17:40 UTC  DONE  all conditions hold
```

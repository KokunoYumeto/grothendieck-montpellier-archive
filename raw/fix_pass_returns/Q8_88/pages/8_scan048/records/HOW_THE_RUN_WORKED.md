# How the run worked: Q8_88_8_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q8_88_8_048

Page: cote 8, scan 48. Written by tools/done.py from out/progress.log, 2026-12-02 11:57:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 10 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:37:55 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=25
2026-12-02 11:38:42 UTC  CROP  P02 P02_c01.jpg scan_box=1166,33,1365,130 size=700x341
2026-12-02 11:38:42 UTC  CROP  P03 P03_c01.jpg scan_box=752,148,859,224 size=700x497
2026-12-02 11:38:42 UTC  CROP  P05 P05_c01.jpg scan_box=1310,164,1374,237 size=614x700
2026-12-02 11:38:42 UTC  CROP  P07 P07_c01.jpg scan_box=995,238,1455,323 size=700x129
2026-12-02 11:38:42 UTC  CROP  P08 P08_c01.jpg scan_box=297,341,491,443 size=700x368
2026-12-02 11:38:42 UTC  CROP  P09 P09_c01.jpg scan_box=1211,307,1497,415 size=700x264
2026-12-02 11:38:43 UTC  CROP  P10 P10_c01.jpg scan_box=456,437,749,538 size=700x241
2026-12-02 11:38:43 UTC  CROP  P11 P11_c01.jpg scan_box=1022,403,1226,506 size=700x353
2026-12-02 11:38:43 UTC  CROP  P12 P12_c01.jpg scan_box=432,535,511,617 size=674x700
2026-12-02 11:38:43 UTC  CROP  P13 P13_c01.jpg scan_box=725,489,946,606 size=700x371
2026-12-02 11:38:43 UTC  CROP  P14 P14_c01.jpg scan_box=1210,526,1300,582 size=700x436
2026-12-02 11:38:43 UTC  CROP  P15 P15_c01.jpg scan_box=448,697,689,820 size=700x357
2026-12-02 11:38:44 UTC  CROP  P15 P15_c02.jpg scan_box=990,676,1253,776 size=700x266
2026-12-02 11:38:44 UTC  CROP  P16 P16_c01.jpg scan_box=828,850,1361,939 size=700x117
2026-12-02 11:38:44 UTC  CROP  P18 P18_c01.jpg scan_box=283,1202,472,1278 size=700x281
2026-12-02 11:38:44 UTC  CROP  P19 P19_c01.jpg scan_box=341,1265,677,1360 size=700x198
2026-12-02 11:38:44 UTC  CROP  P20 P20_c01.jpg scan_box=1237,1578,1314,1634 size=700x509
2026-12-02 11:38:44 UTC  CROP  P21 P21_c01.jpg scan_box=894,1742,1005,1828 size=700x542
2026-12-02 11:38:45 UTC  CROP  P21 P21_c02.jpg scan_box=1059,1712,1297,1814 size=700x300
2026-12-02 11:38:45 UTC  CROP  P21 P21_c03.jpg scan_box=888,1805,1034,1878 size=700x350
2026-12-02 11:38:45 UTC  CROP  P23 P23_c01.jpg scan_box=878,1860,996,1953 size=700x552
2026-12-02 11:38:45 UTC  CROP  P23 P23_c02.jpg scan_box=874,1934,1036,2036 size=700x441
2026-12-02 11:38:46 UTC  CROP  P23 P23_c03.jpg scan_box=598,1889,798,1997 size=700x378
2026-12-02 11:38:46 UTC  CROP  P25 P25_c01.jpg scan_box=646,2058,969,2140 size=700x178
2026-12-02 11:38:46 UTC  CROP  P25 P25_c02.jpg scan_box=950,2058,1138,2140 size=700x305
2026-12-02 11:38:46 UTC  CROP  P25 P25_c03.jpg scan_box=1130,2007,1616,2112 size=700x151
2026-12-02 11:39:27 UTC  CROP  P21 P21_c04.jpg scan_box=875,1811,986,1925 size=682x700
2026-12-02 11:39:27 UTC  CROP  P21 P21_c05.jpg scan_box=1184,1744,1269,1809 size=700x535
2026-12-02 11:40:05 UTC  READINGS  places=21 letters=42 seen_sha256=54d7de1e3a5f46fb0f234c596ff31951dd6870274323a7ba12f8d7d24d0dd002
2026-12-02 11:42:54 UTC  APPLY  places=21 changed=9 page_sha256=e67a50a63cfc9c5f98f17421b9a66bfbd1c98dede198ae130a37a91666e74364 answers_sha256=a4a0767e744ed99f86a1342d984057ce74e631607b48eb3175c75c24a5071566 unknown_commands=0
2026-12-02 11:42:54 UTC  DONE  all conditions hold
2026-12-02 11:55:59 UTC  APPLY  places=21 changed=9 page_sha256=7af881411da63337e8df6c232ec876a2dca3efa8bb9815d7d7ee3d39dcaadd6d answers_sha256=84ee5968acc2856603ddcc3d5f6f1a39c26181a6c994c3f49719fee976436e8a unknown_commands=0
2026-12-02 11:55:59 UTC  DONE  all conditions hold
2026-12-02 11:57:36 UTC  DONE  all conditions hold
```

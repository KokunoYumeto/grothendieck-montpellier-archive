# How the run worked: Q161x5_03_161-5_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x5_03_161-5_028

Page: cote 161-5, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 09:42:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 12 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 6 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 10 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:08:24 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=26
2026-12-02 09:10:51 UTC  CROP  P01 P01_c01.jpg scan_box=366,213,542,320 size=700x426
2026-12-02 09:10:51 UTC  CROP  P01 P01_c02.jpg scan_box=865,204,1216,304 size=700x199
2026-12-02 09:10:51 UTC  CROP  P02 P02_c01.jpg scan_box=538,335,1153,463 size=700x146
2026-12-02 09:10:52 UTC  CROP  P04 P04_c01.jpg scan_box=1408,520,1502,620 size=658x700
2026-12-02 09:10:52 UTC  CROP  P05 P05_c01.jpg scan_box=222,625,497,721 size=700x244
2026-12-02 09:10:52 UTC  CROP  P07 P07_c01.jpg scan_box=1146,818,1355,913 size=700x318
2026-12-02 09:10:52 UTC  CROP  P09 P09_c01.jpg scan_box=362,1012,676,1100 size=700x196
2026-12-02 09:10:52 UTC  CROP  P10 P10_c01.jpg scan_box=804,1217,1012,1309 size=700x310
2026-12-02 09:10:52 UTC  CROP  P11 P11_c01.jpg scan_box=1146,1174,1674,1298 size=700x164
2026-12-02 09:10:53 UTC  CROP  P12 P12_c01.jpg scan_box=206,1328,592,1433 size=700x190
2026-12-02 09:10:53 UTC  CROP  P13 P13_c01.jpg scan_box=1152,1318,1341,1410 size=700x341
2026-12-02 09:10:53 UTC  CROP  P14 P14_c01.jpg scan_box=244,1407,859,1498 size=700x104
2026-12-02 09:10:53 UTC  CROP  P15 P15_c01.jpg scan_box=1154,1402,1432,1481 size=700x199
2026-12-02 09:10:53 UTC  CROP  P16 P16_c01.jpg scan_box=90,1480,593,1563 size=700x116
2026-12-02 09:10:53 UTC  CROP  P16 P16_c02.jpg scan_box=584,1478,1069,1522 size=700x64
2026-12-02 09:10:53 UTC  CROP  P17 P17_c01.jpg scan_box=801,1512,1127,1589 size=700x165
2026-12-02 09:10:54 UTC  CROP  P19 P19_c01.jpg scan_box=594,1656,837,1753 size=700x279
2026-12-02 09:10:54 UTC  CROP  P20 P20_c01.jpg scan_box=1512,1651,1674,1729 size=700x337
2026-12-02 09:10:54 UTC  CROP  P21 P21_c01.jpg scan_box=707,1742,886,1829 size=700x340
2026-12-02 09:10:54 UTC  CROP  P22 P22_c01.jpg scan_box=501,1837,773,1927 size=700x232
2026-12-02 09:10:54 UTC  CROP  P23 P23_c01.jpg scan_box=912,1812,1133,1909 size=700x307
2026-12-02 09:10:54 UTC  CROP  P23 P23_c02.jpg scan_box=1148,1822,1464,1918 size=700x213
2026-12-02 09:10:55 UTC  CROP  P24 P24_c01.jpg scan_box=219,1924,443,2008 size=700x262
2026-12-02 09:10:55 UTC  CROP  P26 P26_c01.jpg scan_box=673,1995,902,2095 size=700x306
2026-12-02 09:14:00 UTC  READINGS  places=21 letters=36 seen_sha256=62722e5a41206d118f42571929fd3e254f9bbdebb9c418cfcd5ee57dc93eba23
2026-12-02 09:21:02 UTC  APPLY  places=21 changed=16 page_sha256=ce563853c82a8b879e6a45ec907115c81b8bdeb60ef9ad5fc4145f8300c831e3 answers_sha256=58af96864753f17fb5f6d63b4f9bb6651e27dad673a18164aaa4fc662e794404 unknown_commands=0
2026-12-02 09:21:02 UTC  DONE  all conditions hold
2026-12-02 09:42:48 UTC  DONE  all conditions hold
```

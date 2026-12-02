# How the run worked: Q82_12_82_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q82_12_82_064

Page: cote 82, scan 64. Written by tools/done.py from out/progress.log, 2026-12-02 13:18:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 9 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:38:50 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=20
2026-12-02 12:40:43 UTC  CROP  P02 P02_c01.jpg scan_box=1022,47,1511,146 size=700x142
2026-12-02 12:40:44 UTC  CROP  P04 P04_c01.jpg scan_box=798,288,1298,432 size=700x202
2026-12-02 12:40:44 UTC  CROP  P07 P07_c01.jpg scan_box=1068,610,1437,731 size=700x230
2026-12-02 12:40:44 UTC  CROP  P10 P10_c01.jpg scan_box=914,843,1069,930 size=700x393
2026-12-02 12:40:44 UTC  CROP  P11 P11_c01.jpg scan_box=593,1113,965,1248 size=700x254
2026-12-02 12:40:45 UTC  CROP  P11 P11_c02.jpg scan_box=525,1243,1145,1328 size=700x96
2026-12-02 12:40:45 UTC  CROP  P12 P12_c01.jpg scan_box=661,1488,1257,1603 size=700x135
2026-12-02 12:40:45 UTC  CROP  P14 P14_c01.jpg scan_box=321,1706,1011,1794 size=700x89
2026-12-02 12:40:46 UTC  CROP  P15 P15_c01.jpg scan_box=1310,1754,1649,1873 size=700x246
2026-12-02 12:40:46 UTC  CROP  P15 P15_c02.jpg scan_box=349,1844,987,1959 size=700x126
2026-12-02 12:40:46 UTC  CROP  P15 P15_c03.jpg scan_box=913,1832,1003,1895 size=700x490
2026-12-02 12:40:46 UTC  CROP  P16 P16_c01.jpg scan_box=345,2011,452,2089 size=700x510
2026-12-02 12:40:46 UTC  CROP  P16 P16_c02.jpg scan_box=644,1933,1146,2090 size=700x219
2026-12-02 12:40:47 UTC  CROP  P16 P16_c03.jpg scan_box=1144,1925,1587,2101 size=700x278
2026-12-02 12:40:47 UTC  CROP  P17 P17_c01.jpg scan_box=370,2121,778,2212 size=700x156 on=G05
2026-12-02 12:40:47 UTC  CROP  P19 P19_c01.jpg scan_box=1148,2221,1299,2346 size=700x579
2026-12-02 12:40:47 UTC  CROP  P20 P20_c01.jpg scan_box=1302,2257,1392,2313 size=700x436
2026-12-02 12:41:59 UTC  READINGS  places=15 letters=30 seen_sha256=e7eac949a06dc06f045314a58046ad5dd1984968568a54993baa9e50beb20080
2026-12-02 12:42:59 UTC  CROP  P16 P16_c04.jpg scan_box=1412,1958,1539,2093 size=659x700
2026-12-02 12:44:05 UTC  APPLY  places=15 changed=3 page_sha256=523294e9533ef2a0065361a129abf11122a9c7ba6435e9a4615fa4e515942cdc answers_sha256=57b822a0a733a627cad441b59f0956b04b599019753185cab47397d61d4be955 unknown_commands=0
2026-12-02 12:44:05 UTC  DONE  all conditions hold
2026-12-02 13:18:10 UTC  DONE  all conditions hold
```

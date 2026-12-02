# How the run worked: Q91_11_91_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_11_91_074

Page: cote 91, scan 74. Written by tools/done.py from out/progress.log, 2026-12-02 13:00:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 5 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:28:29 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=25
2026-12-02 12:29:41 UTC  CROP  P02 P02_c01.jpg scan_box=1437,352,1593,433 size=700x363
2026-12-02 12:29:42 UTC  CROP  P03 P03_c01.jpg scan_box=661,446,948,519 size=700x178
2026-12-02 12:29:43 UTC  CROP  P04 P04_c01.jpg scan_box=1023,447,1090,512 size=700x679
2026-12-02 12:29:44 UTC  CROP  P05 P05_c01.jpg scan_box=1314,429,1608,519 size=700x214
2026-12-02 12:29:44 UTC  CROP  P06 P06_c01.jpg scan_box=1004,625,1391,710 size=700x154
2026-12-02 12:29:45 UTC  CROP  P07 P07_c01.jpg scan_box=409,761,538,830 size=700x374
2026-12-02 12:29:45 UTC  CROP  P08 P08_c01.jpg scan_box=631,753,798,821 size=700x285
2026-12-02 12:29:46 UTC  CROP  P09 P09_c01.jpg scan_box=874,741,1011,823 size=700x419
2026-12-02 12:29:46 UTC  CROP  P12 P12_c01.jpg scan_box=889,862,1108,939 size=700x246
2026-12-02 12:29:46 UTC  CROP  P13 P13_c01.jpg scan_box=1224,848,1692,961 size=700x169
2026-12-02 12:29:46 UTC  CROP  P14 P14_c01.jpg scan_box=393,985,841,1079 size=700x147
2026-12-02 12:29:47 UTC  CROP  P16 P16_c01.jpg scan_box=704,1265,1246,1346 size=700x105
2026-12-02 12:29:47 UTC  CROP  P16 P16_c02.jpg scan_box=1251,1265,1721,1360 size=700x141
2026-12-02 12:29:47 UTC  CROP  P17 P17_c01.jpg scan_box=1181,1573,1376,1664 size=700x327
2026-12-02 12:29:47 UTC  CROP  P20 P20_c01.jpg scan_box=1277,1880,1417,1964 size=700x420
2026-12-02 12:29:48 UTC  CROP  P21 P21_c01.jpg scan_box=1081,1986,1185,2059 size=700x491
2026-12-02 12:29:48 UTC  CROP  P23 P23_c01.jpg scan_box=873,2073,1134,2144 size=700x190
2026-12-02 12:29:48 UTC  CROP  P25 P25_c01.jpg scan_box=987,2141,1417,2217 size=700x124
2026-12-02 12:31:34 UTC  READINGS  places=17 letters=34 seen_sha256=ce2500d7bd5734dd06f8ca7b020a010d66d4e227c5d9cd3007aa9b5221a2de1b
2026-12-02 12:34:07 UTC  CROP  P07 P07_c02.jpg scan_box=1554,632,1662,700 size=700x441 on=G02
2026-12-02 12:35:55 UTC  APPLY  places=17 changed=10 page_sha256=cf535a987b0041e2bed1460d5cf5d2d0dc4081cc967d3bf3ebcfa7d2656630cd answers_sha256=e7c6783a8629f6dd3ac03d93c351dd39578712081347bc1229d77fb1851dedd6 unknown_commands=0
2026-12-02 12:35:55 UTC  DONE  all conditions hold
2026-12-02 12:57:55 UTC  DONE  all conditions hold
2026-12-02 13:00:30 UTC  DONE  all conditions hold
```

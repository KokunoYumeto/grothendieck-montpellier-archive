# How the run worked: Q131_04_131_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q131_04_131_035

Page: cote 131, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 09:37:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 5 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:17:07 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=21
2026-12-02 09:18:43 UTC  CROP  P01 P01_c01.jpg scan_box=1216,213,1370,324 size=700x505
2026-12-02 09:18:43 UTC  CROP  P02 P02_c01.jpg scan_box=283,347,353,422 size=653x700
2026-12-02 09:18:44 UTC  CROP  P03 P03_c01.jpg scan_box=511,341,723,404 size=700x208
2026-12-02 09:18:44 UTC  CROP  P09 P09_c01.jpg scan_box=1133,945,1418,1020 size=700x184
2026-12-02 09:18:44 UTC  CROP  P10 P10_c01.jpg scan_box=667,1111,765,1196 size=700x607
2026-12-02 09:18:44 UTC  CROP  P11 P11_c01.jpg scan_box=969,1111,1053,1201 size=653x700
2026-12-02 09:18:44 UTC  CROP  P12 P12_c01.jpg scan_box=1427,1208,1523,1301 size=700x678
2026-12-02 09:18:44 UTC  CROP  P13 P13_c01.jpg scan_box=677,1328,821,1401 size=700x355
2026-12-02 09:18:44 UTC  CROP  P15 P15_c01.jpg scan_box=1320,1311,1466,1391 size=700x384
2026-12-02 09:18:45 UTC  CROP  P16 P16_c01.jpg scan_box=1534,1304,1668,1388 size=700x439
2026-12-02 09:18:45 UTC  CROP  P17 P17_c01.jpg scan_box=666,1488,974,1582 size=700x214
2026-12-02 09:18:45 UTC  CROP  P19 P19_c01.jpg scan_box=815,1676,1163,1888 size=700x426
2026-12-02 09:18:45 UTC  CROP  P19 P19_c02.jpg scan_box=1239,1662,1591,1760 size=700x195
2026-12-02 09:18:45 UTC  CROP  P21 P21_c01.jpg scan_box=1023,1875,1610,1976 size=700x120
2026-12-02 09:18:45 UTC  CROP  P23 P23_c01.jpg scan_box=99,948,551,1239 size=700x451
2026-12-02 09:18:45 UTC  CROP  P24 P24_c01.jpg scan_box=45,1246,528,1583 size=700x488
2026-12-02 09:18:46 UTC  CROP  P24 P24_c02.jpg scan_box=256,1265,447,1441 size=700x645
2026-12-02 09:18:46 UTC  CROP  P25 P25_c01.jpg scan_box=38,1613,616,1965 size=700x426
2026-12-02 09:18:46 UTC  CROP  P25 P25_c02.jpg scan_box=321,1720,604,1927 size=700x512
2026-12-02 09:21:14 UTC  READINGS  places=16 letters=30 seen_sha256=04a6e43e8657092e630b4384fe1a347528b1a829612099e0b2105c68ff45ddaa
2026-12-02 09:22:30 UTC  CROP  P08 P08_c01.jpg scan_box=1366,836,1594,915 size=700x243
2026-12-02 09:24:02 UTC  APPLY  places=16 changed=10 page_sha256=f39e22af79f5e4163b22b6abf828450182c7cb5f8ae92f8f648bf700d6b46238 answers_sha256=5d3332d078e383a879a84df9b24516ae469645f222afad2e6df24a2db00ac5e9 unknown_commands=0
2026-12-02 09:24:02 UTC  DONE  all conditions hold
2026-12-02 09:37:05 UTC  DONE  all conditions hold
```

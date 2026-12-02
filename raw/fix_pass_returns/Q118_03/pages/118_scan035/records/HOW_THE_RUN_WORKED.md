# How the run worked: Q118_03_118_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_03_118_035

Page: cote 118, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 12:01:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: P12 (none (G03 x1.00)).

## The log

```
2026-12-02 11:52:26 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=16
2026-12-02 11:53:11 UTC  CROP  P01 P01_c01.jpg scan_box=902,182,1411,272 size=700x124
2026-12-02 11:53:11 UTC  CROP  P02 P02_c01.jpg scan_box=586,515,845,628 size=700x305
2026-12-02 11:53:12 UTC  CROP  P02 P02_c02.jpg scan_box=816,396,924,479 size=700x538
2026-12-02 11:53:12 UTC  CROP  P05 P05_c01.jpg scan_box=653,724,1067,861 size=700x232
2026-12-02 11:53:12 UTC  CROP  P06 P06_c01.jpg scan_box=402,996,722,1122 size=700x276
2026-12-02 11:53:12 UTC  CROP  P08 P08_c01.jpg scan_box=1122,959,1248,1029 size=700x389
2026-12-02 11:53:13 UTC  CROP  P09 P09_c01.jpg scan_box=1235,926,1387,1037 size=700x511
2026-12-02 11:53:13 UTC  CROP  P11 P11_c01.jpg scan_box=981,1347,1376,1448 size=700x179
2026-12-02 11:53:13 UTC  CROP  P14 P14_c01.jpg scan_box=289,1698,408,1775 size=700x453 on=G04
2026-12-02 11:53:13 UTC  CROP  P16 P16_c01.jpg scan_box=635,1776,1147,1998 size=700x304
2026-12-02 11:53:13 UTC  CROP  P16 P16_c02.jpg scan_box=695,2049,1152,2158 size=700x167
2026-12-02 11:53:14 UTC  CROP  P16 P16_c03.jpg scan_box=1424,2110,1719,2220 size=700x261
2026-12-02 11:53:14 UTC  CROP  P16 P16_c04.jpg scan_box=355,1965,816,2377 size=700x626
2026-12-02 11:54:36 UTC  READINGS  places=11 letters=22 seen_sha256=6d5b642aac57526fc12b63beabdda455701f4503bc1383cb55449e7ddae5fe3a
2026-12-02 11:55:48 UTC  CROP  P07 P07_c01.jpg scan_box=1040,951,1126,1035 size=700x684
2026-12-02 11:58:27 UTC  APPLY  places=11 changed=4 page_sha256=fd6cb05bd4c42372ee5857f592422b3912e8dcf4907adc16906bd8cb23a39a47 answers_sha256=191d8256bc3ca646032cfb1cfa380f2978c7763434fa6099bb0a5c8225b8f8ce unknown_commands=0
2026-12-02 11:58:27 UTC  DONE  all conditions hold
2026-12-02 12:01:40 UTC  DONE  all conditions hold
```

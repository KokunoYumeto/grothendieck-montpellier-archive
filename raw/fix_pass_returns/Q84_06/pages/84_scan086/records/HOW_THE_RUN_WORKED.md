# How the run worked: Q84_06_84_086

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_06_84_086

Page: cote 84, scan 86. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:31:12 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=34
2026-12-02 09:32:19 UTC  CROP  P02 P02_c01.jpg scan_box=495,51,801,132 size=700x185
2026-12-02 09:32:20 UTC  CROP  P04 P04_c01.jpg scan_box=1427,62,1586,132 size=700x308
2026-12-02 09:32:20 UTC  CROP  P07 P07_c01.jpg scan_box=1369,149,1503,228 size=700x413
2026-12-02 09:32:20 UTC  CROP  P08 P08_c01.jpg scan_box=373,227,1039,319 size=700x97
2026-12-02 09:32:20 UTC  CROP  P10 P10_c01.jpg scan_box=720,397,976,494 size=700x265
2026-12-02 09:32:20 UTC  CROP  P11 P11_c01.jpg scan_box=725,564,1175,638 size=700x115
2026-12-02 09:32:20 UTC  CROP  P11 P11_c02.jpg scan_box=1139,544,1459,625 size=700x177
2026-12-02 09:32:20 UTC  CROP  P12 P12_c01.jpg scan_box=1394,616,1597,691 size=700x259
2026-12-02 09:32:21 UTC  CROP  P15 P15_c01.jpg scan_box=1390,668,1670,745 size=700x192
2026-12-02 09:32:21 UTC  CROP  P16 P16_c01.jpg scan_box=888,763,1301,847 size=700x142
2026-12-02 09:32:21 UTC  CROP  P18 P18_c01.jpg scan_box=1270,971,1607,1066 size=700x197
2026-12-02 09:32:21 UTC  CROP  P18 P18_c02.jpg scan_box=851,1071,1208,1289 size=700x427
2026-12-02 09:32:21 UTC  CROP  P18 P18_c03.jpg scan_box=1357,1056,1628,1268 size=700x548
2026-12-02 09:32:21 UTC  CROP  P19 P19_c01.jpg scan_box=906,1620,990,1720 size=588x700
2026-12-02 09:32:22 UTC  CROP  P21 P21_c01.jpg scan_box=1234,1574,1614,1714 size=700x258
2026-12-02 09:32:22 UTC  CROP  P22 P22_c01.jpg scan_box=632,1729,1174,1831 size=700x132
2026-12-02 09:32:22 UTC  CROP  P23 P23_c01.jpg scan_box=827,1822,1443,1939 size=700x133
2026-12-02 09:32:22 UTC  CROP  P24 P24_c01.jpg scan_box=462,1951,591,2020 size=700x374
2026-12-02 09:32:22 UTC  CROP  P25 P25_c01.jpg scan_box=818,1934,1397,2036 size=700x123 on=G05
2026-12-02 09:32:22 UTC  CROP  P26 P26_c01.jpg scan_box=434,2006,791,2118 size=700x220
2026-12-02 09:32:22 UTC  CROP  P34 P34_c01.jpg scan_box=876,2283,1026,2349 size=700x308
2026-12-02 09:32:23 UTC  CROP  P34 P34_c02.jpg scan_box=1044,2278,1206,2351 size=700x315
2026-12-02 09:34:09 UTC  CROP  P11 P11_c03.jpg scan_box=959,571,1103,634 size=700x306
2026-12-02 09:34:09 UTC  CROP  X01 X01_c01.jpg scan_box=484,2258,620,2319 size=700x314 on=G05
2026-12-02 09:34:55 UTC  READINGS  places=18 letters=36 seen_sha256=846eadf38e029dc2d16168df47416aa3a42bd54690f3b681e8bc777d489b13d9
2026-12-02 09:38:30 UTC  APPLY  places=18 changed=7 page_sha256=fb74e20f36428347e8a0a47fc058c1ac7c00a473d156c005b078516ce92fc776 answers_sha256=62116bd7000de7dabd39b4573da8fa38e2e86dbca7e2fd218de400c4600b7c11 unknown_commands=0
2026-12-02 09:38:31 UTC  DONE  all conditions hold
2026-12-02 09:40:00 UTC  DONE  all conditions hold
```

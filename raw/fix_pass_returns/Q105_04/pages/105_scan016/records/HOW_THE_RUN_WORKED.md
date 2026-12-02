# How the run worked: Q105_04_105_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q105_04_105_016

Page: cote 105, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 09:35:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:02:43 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=14
2026-12-02 09:03:49 UTC  CROP  P01 P01_c01.jpg scan_box=634,271,893,364 size=700x251
2026-12-02 09:03:49 UTC  CROP  P02 P02_c01.jpg scan_box=1837,245,2140,338 size=700x215
2026-12-02 09:03:50 UTC  CROP  P05 P05_c01.jpg scan_box=280,893,613,1076 size=700x385
2026-12-02 09:03:50 UTC  CROP  P06 P06_c01.jpg scan_box=304,1040,511,1157 size=700x396
2026-12-02 09:03:50 UTC  CROP  P09 P09_c01.jpg scan_box=997,1068,1482,1234 size=700x240
2026-12-02 09:03:50 UTC  CROP  P10 P10_c01.jpg scan_box=793,1252,1385,1386 size=700x158
2026-12-02 09:03:50 UTC  CROP  P10 P10_c02.jpg scan_box=1526,1228,2057,1437 size=700x276
2026-12-02 09:03:50 UTC  CROP  P11 P11_c01.jpg scan_box=654,1559,1302,1767 size=700x225
2026-12-02 09:03:51 UTC  CROP  P12 P12_c01.jpg scan_box=488,1904,817,2040 size=700x289
2026-12-02 09:03:51 UTC  CROP  P14 P14_c01.jpg scan_box=161,2437,380,2584 size=700x470
2026-12-02 09:03:51 UTC  CROP  P15 P15_c01.jpg scan_box=375,2437,597,2574 size=700x432
2026-12-02 09:03:51 UTC  CROP  P15 P15_c02.jpg scan_box=845,2558,1015,2733 size=680x700
2026-12-02 09:03:51 UTC  CROP  P16 P16_c01.jpg scan_box=41,862,422,1512 size=410x700 on=page.jpg
2026-12-02 09:03:51 UTC  CROP  P17 P17_c01.jpg scan_box=15,1486,458,2099 size=506x700 on=page.jpg
2026-12-02 09:10:34 UTC  CROP  P16 P16_c02.jpg scan_box=10,1164,474,1782 size=526x700 on=page.jpg
2026-12-02 09:11:25 UTC  READINGS  places=13 letters=25 seen_sha256=64cb4fd9b1cdc97d63177ce19f235e0f12b18e8d6f9973b0b817aa54bc4ca161
2026-12-02 09:12:37 UTC  CROP  P17 P17_c02.jpg scan_box=907,1544,1323,1614 size=700x118 on=G03
2026-12-02 09:12:38 UTC  CROP  P10 P10_c03.jpg scan_box=1832,1254,2043,1358 size=700x345
2026-12-02 09:14:00 UTC  CROP  X01 X01_c01.jpg scan_box=1487,2511,1918,2615 size=700x169 on=G05
2026-12-02 09:15:02 UTC  APPLY  places=13 changed=9 page_sha256=c53afbf25e324be8496d01ce309fd2ec285c00757d3d03f72be0dc81f50c0356 answers_sha256=c21a9113f4b70677fb6598a3ab89689b31fae119b356bb102854f1ce26a57842 unknown_commands=0
2026-12-02 09:15:03 UTC  DONE  all conditions hold
2026-12-02 09:35:19 UTC  DONE  all conditions hold
```

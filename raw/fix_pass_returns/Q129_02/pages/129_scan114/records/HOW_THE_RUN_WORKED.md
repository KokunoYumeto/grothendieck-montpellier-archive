# How the run worked: Q129_02_129_114

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q129_02_129_114

Page: cote 129, scan 114. Written by tools/done.py from out/progress.log, 2026-12-02 12:04:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 7 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:34:51 UTC  PLACES  places=15 pictures=5 his=7 placed_by_map=21
2026-12-02 11:36:55 UTC  CROP  P01 P01_c01.jpg scan_box=729,232,866,289 size=700x291
2026-12-02 11:36:56 UTC  CROP  P05 P05_c01.jpg scan_box=574,659,793,727 size=700x217
2026-12-02 11:36:56 UTC  CROP  P07 P07_c01.jpg scan_box=1132,604,1318,664 size=700x226
2026-12-02 11:36:56 UTC  CROP  P08 P08_c01.jpg scan_box=771,725,1214,889 size=700x259
2026-12-02 11:36:56 UTC  CROP  P09 P09_c01.jpg scan_box=487,966,661,1028 size=700x249
2026-12-02 11:36:56 UTC  CROP  P10 P10_c01.jpg scan_box=834,1061,1047,1163 size=700x335
2026-12-02 11:36:56 UTC  CROP  P11 P11_c01.jpg scan_box=1501,1039,1668,1122 size=700x348
2026-12-02 11:36:57 UTC  CROP  P12 P12_c01.jpg scan_box=785,1121,1101,1176 size=700x122
2026-12-02 11:36:57 UTC  CROP  P13 P13_c01.jpg scan_box=479,1186,685,1282 size=700x326
2026-12-02 11:36:57 UTC  CROP  P14 P14_c01.jpg scan_box=394,1466,523,1554 size=700x478
2026-12-02 11:36:57 UTC  CROP  P15 P15_c01.jpg scan_box=751,1547,920,1628 size=700x336
2026-12-02 11:36:57 UTC  CROP  P16 P16_c01.jpg scan_box=348,1634,460,1728 size=700x588
2026-12-02 11:36:57 UTC  CROP  P19 P19_c01.jpg scan_box=1403,1945,1502,2018 size=700x516
2026-12-02 11:36:57 UTC  CROP  P20 P20_c01.jpg scan_box=509,2027,718,2108 size=700x271
2026-12-02 11:36:58 UTC  CROP  P21 P21_c01.jpg scan_box=1565,2126,1668,2222 size=700x652
2026-12-02 11:40:14 UTC  READINGS  places=15 letters=29 seen_sha256=3f35dcd53922c5b034b2ea09b81295f8e8ecf6972dfe999752ca168b76f2a7b4
2026-12-02 11:42:49 UTC  CROP  P01 P01_c02.jpg scan_box=1174,302,1284,370 size=700x433
2026-12-02 11:42:50 UTC  CROP  P14 P14_c02.jpg scan_box=712,1440,1075,1537 size=700x187
2026-12-02 11:42:50 UTC  CROP  X01 X01_c01.jpg scan_box=1172,882,1415,960 size=700x225 on=G02
2026-12-02 11:42:50 UTC  CROP  X02 X02_c01.jpg scan_box=995,1632,1237,1716 size=700x243 on=G04
2026-12-02 11:46:01 UTC  APPLY  places=15 changed=12 page_sha256=386adf5760334e22c5c51f017fc4207ac56f480a01b2dfe4cc89969ef334711f answers_sha256=acd10a2a2eeb9e1eed0dbc221008ec34c7a65d0085ae547866dfc5eac5f9a1b6 unknown_commands=0
2026-12-02 11:46:01 UTC  DONE  all conditions hold
2026-12-02 12:04:15 UTC  DONE  all conditions hold
```

# How the run worked: Q157x5_41_157-5_206

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_41_157-5_206

Page: cote 157-5, scan 206. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:44 UTC.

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
| mine | 9 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| changed, without a close-up | 2 |

Changed without a close-up: P13 (none (G03 x0.70)), P24 (none (G05 x0.89)).

## The log

```
2026-12-03 15:31:50 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=26
2026-12-03 15:32:58 UTC  CROP  P01 P01_c01.jpg scan_box=605,175,728,261 size=700x489
2026-12-03 15:32:58 UTC  CROP  P01 P01_c02.jpg scan_box=741,141,816,195 size=700x504
2026-12-03 15:32:59 UTC  CROP  P08 P08_c01.jpg scan_box=1215,637,1520,734 size=700x223
2026-12-03 15:32:59 UTC  CROP  P10 P10_c01.jpg scan_box=769,801,1188,883 size=700x137
2026-12-03 15:32:59 UTC  CROP  P11 P11_c01.jpg scan_box=565,902,894,1004 size=700x217
2026-12-03 15:32:59 UTC  CROP  P12 P12_c01.jpg scan_box=835,1028,1030,1126 size=700x352
2026-12-03 15:33:00 UTC  CROP  P12 P12_c02.jpg scan_box=1102,984,1256,1096 size=700x509
2026-12-03 15:33:00 UTC  CROP  P14 P14_c01.jpg scan_box=788,1400,1538,1483 size=700x77
2026-12-03 15:33:01 UTC  CROP  P15 P15_c01.jpg scan_box=1081,1537,1200,1605 size=700x400
2026-12-03 15:33:01 UTC  CROP  P17 P17_c01.jpg scan_box=724,1746,1123,1877 size=700x230
2026-12-03 15:33:01 UTC  CROP  P17 P17_c02.jpg scan_box=1142,1696,1437,1820 size=700x294
2026-12-03 15:33:02 UTC  CROP  P18 P18_c01.jpg scan_box=310,2033,538,2123 size=700x276
2026-12-03 15:33:02 UTC  CROP  P21 P21_c01.jpg scan_box=725,2056,1098,2157 size=700x190
2026-12-03 15:33:02 UTC  CROP  P23 P23_c01.jpg scan_box=517,2171,668,2241 size=700x325
2026-12-03 15:33:02 UTC  CROP  P27 P27_c01.jpg scan_box=1279,876,1666,1022 size=700x264 on=G03
2026-12-03 15:33:03 UTC  CROP  P27 P27_c02.jpg scan_box=1279,1001,1666,1159 size=700x286 on=G03
2026-12-03 15:33:03 UTC  CROP  P29 P29_c01.jpg scan_box=15,1733,344,2260 size=437x700
2026-12-03 15:35:14 UTC  READINGS  places=15 letters=15 seen_sha256=233deac46b897d81bc65f8048102d959036d0f68d72d4483760f9cdcb1fd620f
2026-12-03 15:37:09 UTC  CROP  P15 P15_c02.jpg scan_box=1572,2021,1665,2097 size=700x572 on=G05
2026-12-03 15:38:25 UTC  APPLY  places=15 changed=15 page_sha256=204e7d6e5013e091d8563a48f66f831f4416e9e959b9fe8b9f1f86d1a1622418 answers_sha256=f4e99308d1d5af0f32bc84731e5bec13000ec393129e3a932623ce6fd4dd3ae9 unknown_commands=0
2026-12-03 15:38:25 UTC  DONE  all conditions hold
2026-12-03 16:00:44 UTC  DONE  all conditions hold
```

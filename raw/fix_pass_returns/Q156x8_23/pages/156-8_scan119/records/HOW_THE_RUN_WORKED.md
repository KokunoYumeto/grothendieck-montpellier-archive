# How the run worked: Q156x8_23_156-8_119

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_23_156-8_119

Page: cote 156-8, scan 119. Written by tools/done.py from out/progress.log, 2026-12-03 14:49:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 6.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:40:38 UTC  PLACES  places=18 pictures=7 his=0 placed_by_map=27
2026-12-03 14:42:07 UTC  CROP  P03 P03_c01.jpg scan_box=543,353,598,427 size=520x700
2026-12-03 14:42:07 UTC  CROP  P04 P04_c01.jpg scan_box=296,485,792,570 size=700x120 on=G03
2026-12-03 14:42:07 UTC  CROP  P04 P04_c02.jpg scan_box=302,565,863,652 size=700x109 on=G03
2026-12-03 14:42:07 UTC  CROP  P05 P05_c01.jpg scan_box=1310,215,1661,310 size=700x189
2026-12-03 14:42:08 UTC  CROP  P06 P06_c01.jpg scan_box=1227,289,1635,339 size=700x86
2026-12-03 14:42:08 UTC  CROP  P07 P07_c01.jpg scan_box=886,337,1131,435 size=700x280
2026-12-03 14:42:08 UTC  CROP  P07 P07_c02.jpg scan_box=1191,332,1631,397 size=700x103
2026-12-03 14:42:08 UTC  CROP  P08 P08_c01.jpg scan_box=885,393,1340,466 size=700x112
2026-12-03 14:42:08 UTC  CROP  P09 P09_c01.jpg scan_box=883,434,1491,494 size=700x69
2026-12-03 14:42:08 UTC  CROP  P10 P10_c01.jpg scan_box=885,488,1514,549 size=700x68
2026-12-03 14:42:08 UTC  CROP  P11 P11_c01.jpg scan_box=1002,521,1643,634 size=700x123
2026-12-03 14:42:09 UTC  CROP  P16 P16_c01.jpg scan_box=285,1081,402,1213 size=620x700
2026-12-03 14:42:09 UTC  CROP  P16 P16_c02.jpg scan_box=695,1047,1088,1221 size=700x310
2026-12-03 14:42:09 UTC  CROP  P19 P19_c01.jpg scan_box=1157,1334,1288,1426 size=700x492
2026-12-03 14:42:09 UTC  CROP  P22 P22_c01.jpg scan_box=1167,1493,1607,1576 size=700x132
2026-12-03 14:42:09 UTC  CROP  P23 P23_c01.jpg scan_box=478,1582,986,1686 size=700x143
2026-12-03 14:42:09 UTC  CROP  P24 P24_c01.jpg scan_box=435,1810,981,1940 size=700x167
2026-12-03 14:42:10 UTC  CROP  P25 P25_c01.jpg scan_box=464,1924,543,1978 size=700x478
2026-12-03 14:42:10 UTC  CROP  P26 P26_c01.jpg scan_box=687,1874,905,1985 size=700x356
2026-12-03 14:42:10 UTC  CROP  P27 P27_c01.jpg scan_box=610,2013,1077,2213 size=700x300
2026-12-03 14:42:10 UTC  CROP  P28 P28_c01.jpg scan_box=300,2246,582,2327 size=700x201
2026-12-03 14:42:10 UTC  CROP  P28 P28_c02.jpg scan_box=558,2238,1083,2351 size=700x151
2026-12-03 14:42:10 UTC  CROP  P14 P14_c01.jpg scan_box=1011,926,1453,1007 size=700x128
2026-12-03 14:43:40 UTC  READINGS  places=18 letters=36 seen_sha256=19ab932467bad74347c6e735305820c98c74a307229d59ec244d22bccf952822
2026-12-03 14:43:59 UTC  CROP  P23 P23_c02.jpg scan_box=510,1616,579,1675 size=700x599
2026-12-03 14:44:00 UTC  CROP  P27 P27_c02.jpg scan_box=1289,2007,1344,2074 size=575x700
2026-12-03 14:47:07 UTC  APPLY  places=18 changed=7 page_sha256=b9288ecfe91f4bf71a9de9beb8a69cec2c9c8d798a479292eb992fcf21a1d5d4 answers_sha256=1b5bcf5f5f8bd25ce3bf76d512c6f38c4cda44e012a907a6218e8672ac5ce998 unknown_commands=0
2026-12-03 14:47:07 UTC  DONE  all conditions hold
2026-12-03 14:49:36 UTC  DONE  all conditions hold
```

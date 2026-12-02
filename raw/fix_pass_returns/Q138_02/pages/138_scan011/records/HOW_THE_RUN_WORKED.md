# How the run worked: Q138_02_138_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_02_138_011

Page: cote 138, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 13:29:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:00:33 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=28
2026-12-02 13:01:45 UTC  CROP  P01 P01_c01.jpg scan_box=443,119,734,254 size=700x325
2026-12-02 13:01:45 UTC  CROP  P01 P01_c02.jpg scan_box=822,155,903,231 size=700x657
2026-12-02 13:01:45 UTC  CROP  P03 P03_c01.jpg scan_box=1203,197,1563,320 size=700x239
2026-12-02 13:01:46 UTC  CROP  P05 P05_c01.jpg scan_box=434,491,521,577 size=700x692
2026-12-02 13:01:46 UTC  CROP  P06 P06_c01.jpg scan_box=248,581,475,683 size=700x315
2026-12-02 13:01:46 UTC  CROP  P09 P09_c01.jpg scan_box=428,695,734,814 size=700x272
2026-12-02 13:01:46 UTC  CROP  P10 P10_c01.jpg scan_box=1008,644,1213,776 size=700x451
2026-12-02 13:01:47 UTC  CROP  P11 P11_c01.jpg scan_box=475,773,872,927 size=700x272
2026-12-02 13:01:47 UTC  CROP  P13 P13_c01.jpg scan_box=1139,916,1360,1045 size=700x409
2026-12-02 13:01:47 UTC  CROP  P14 P14_c01.jpg scan_box=967,1061,1241,1151 size=700x230
2026-12-02 13:01:47 UTC  CROP  P15 P15_c01.jpg scan_box=889,1165,1006,1386 size=371x700
2026-12-02 13:01:48 UTC  CROP  P15 P15_c02.jpg scan_box=440,1154,787,1306 size=700x307
2026-12-02 13:01:48 UTC  CROP  P19 P19_c01.jpg scan_box=1276,1667,1506,1780 size=700x344
2026-12-02 13:01:48 UTC  CROP  P21 P21_c01.jpg scan_box=649,2012,890,2097 size=700x247
2026-12-02 13:01:48 UTC  CROP  P24 P24_c01.jpg scan_box=282,2052,640,2162 size=700x215
2026-12-02 13:01:49 UTC  CROP  P25 P25_c01.jpg scan_box=705,2184,797,2268 size=700x639
2026-12-02 13:01:49 UTC  CROP  P26 P26_c01.jpg scan_box=1492,2163,1659,2249 size=700x360
2026-12-02 13:02:48 UTC  READINGS  places=17 letters=31 seen_sha256=3de84bc1c3befa6178ac870c3057d85734610e69005624b86a54d1cafcd415b7
2026-12-02 13:03:55 UTC  CROP  P01 P01_c03.jpg scan_box=377,158,452,223 size=700x607
2026-12-02 13:03:55 UTC  CROP  P01 P01_c04.jpg scan_box=902,153,1038,221 size=700x350
2026-12-02 13:03:56 UTC  CROP  P15 P15_c03.jpg scan_box=961,1172,1102,1249 size=700x382
2026-12-02 13:03:56 UTC  CROP  X01 X01_c01.jpg scan_box=1041,1810,1301,1890 size=700x215 on=G03
2026-12-02 13:04:53 UTC  APPLY  places=17 changed=9 page_sha256=63397efdae7af9e42a66c1cf7e2e788f220c9c73950a57ed1b560ea2cce25c14 answers_sha256=bb61e060688132140d111f0d6c9bcee99b3a3619c70646cb1dbbd3f9b9c10e5e unknown_commands=0
2026-12-02 13:04:53 UTC  DONE  all conditions hold
2026-12-02 13:27:36 UTC  DONE  all conditions hold
2026-12-02 13:29:00 UTC  DONE  all conditions hold
```

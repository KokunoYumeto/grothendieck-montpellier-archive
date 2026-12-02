# How the run worked: P79_22_79_231

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_22_79_231

Page: cote 79, scan 231. Written by tools/done.py from out/progress.log, 2026-12-02 08:23:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:19:06 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=25
2026-12-02 08:20:33 UTC  CROP  P01 P01_c01.jpg scan_box=1305,74,1375,149 size=653x700
2026-12-02 08:20:33 UTC  CROP  P03 P03_c01.jpg scan_box=903,221,1233,298 size=700x163
2026-12-02 08:20:33 UTC  CROP  P04 P04_c01.jpg scan_box=346,405,458,486 size=700x506
2026-12-02 08:20:33 UTC  CROP  P05 P05_c01.jpg scan_box=1391,363,1653,431 size=700x182
2026-12-02 08:20:33 UTC  CROP  P08 P08_c01.jpg scan_box=1003,482,1079,568 size=619x700
2026-12-02 08:20:34 UTC  CROP  P10 P10_c01.jpg scan_box=525,563,652,622 size=700x325
2026-12-02 08:20:34 UTC  CROP  P12 P12_c01.jpg scan_box=797,729,1199,813 size=700x146
2026-12-02 08:20:34 UTC  CROP  P13 P13_c01.jpg scan_box=641,923,772,1001 size=700x417
2026-12-02 08:20:34 UTC  CROP  P14 P14_c01.jpg scan_box=520,1078,930,1204 size=700x215
2026-12-02 08:20:34 UTC  CROP  P14 P14_c02.jpg scan_box=1096,1071,1373,1183 size=700x283
2026-12-02 08:20:34 UTC  CROP  P15 P15_c01.jpg scan_box=1036,1267,1630,1555 size=700x339
2026-12-02 08:20:34 UTC  CROP  P16 P16_c01.jpg scan_box=697,1704,856,1785 size=700x357
2026-12-02 08:20:35 UTC  CROP  P18 P18_c01.jpg scan_box=1000,1677,1162,1774 size=700x419
2026-12-02 08:20:35 UTC  CROP  P19 P19_c01.jpg scan_box=553,1744,784,1868 size=700x376
2026-12-02 08:20:35 UTC  CROP  P20 P20_c01.jpg scan_box=610,1861,879,1974 size=700x294
2026-12-02 08:20:35 UTC  CROP  P20 P20_c02.jpg scan_box=642,2036,911,2097 size=700x159
2026-12-02 08:20:35 UTC  CROP  P23 P23_c01.jpg scan_box=1387,2065,1659,2154 size=700x229
2026-12-02 08:20:35 UTC  CROP  P24 P24_c01.jpg scan_box=370,2224,610,2317 size=700x271
2026-12-02 08:20:36 UTC  CROP  P25 P25_c01.jpg scan_box=1130,2189,1221,2250 size=700x469
2026-12-02 08:21:49 UTC  READINGS  places=17 letters=33 seen_sha256=5d6ff6bfebc7795ddacd50e74f8b58cb8854f6aa3ddaa3120b7faaadc0aa5f91
2026-12-02 08:23:48 UTC  APPLY  places=17 changed=4 page_sha256=63aa92f2c758ce38708a228fc93384f416d1147e709d88269ed2ab2a031f3200 answers_sha256=cf0f48d3aa7ba4e292a6a7c36b74b2b6eb8f2fef5056284278fcf068d7e3efdd unknown_commands=0
2026-12-02 08:23:48 UTC  DONE  all conditions hold
```

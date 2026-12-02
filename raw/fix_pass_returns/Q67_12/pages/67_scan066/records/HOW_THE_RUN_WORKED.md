# How the run worked: Q67_12_67_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_12_67_066

Page: cote 67, scan 66. Written by tools/done.py from out/progress.log, 2026-12-02 12:49:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:15:09 UTC  PLACES  places=15 pictures=3 his=0 placed_by_map=20
2026-12-02 12:16:09 UTC  CROP  P03 P03_c01.jpg scan_box=1252,185,1550,317 size=700x310
2026-12-02 12:16:09 UTC  CROP  P04 P04_c01.jpg scan_box=670,322,1000,437 size=700x244
2026-12-02 12:16:09 UTC  CROP  P05 P05_c01.jpg scan_box=954,528,1127,608 size=700x324
2026-12-02 12:16:10 UTC  CROP  P06 P06_c01.jpg scan_box=1280,505,1666,663 size=700x287
2026-12-02 12:16:10 UTC  CROP  P08 P08_c01.jpg scan_box=292,707,550,791 size=700x228
2026-12-02 12:16:10 UTC  CROP  P10 P10_c01.jpg scan_box=316,791,678,883 size=700x178
2026-12-02 12:16:10 UTC  CROP  P11 P11_c01.jpg scan_box=1209,1006,1468,1058 size=700x141
2026-12-02 12:16:10 UTC  CROP  P13 P13_c01.jpg scan_box=950,1253,1403,1367 size=700x176
2026-12-02 12:16:11 UTC  CROP  P15 P15_c01.jpg scan_box=746,1663,859,1757 size=700x582
2026-12-02 12:16:11 UTC  CROP  P16 P16_c01.jpg scan_box=761,1754,1023,1871 size=700x313
2026-12-02 12:16:11 UTC  CROP  P18 P18_c01.jpg scan_box=803,2087,903,2180 size=700x651
2026-12-02 12:16:11 UTC  CROP  P19 P19_c01.jpg scan_box=1300,2020,1564,2155 size=700x358
2026-12-02 12:16:11 UTC  CROP  P20 P20_c01.jpg scan_box=938,2162,1094,2284 size=700x547
2026-12-02 12:16:12 UTC  CROP  P21 P21_c01.jpg scan_box=11,2033,471,2353 size=700x487 on=page.jpg
2026-12-02 12:16:49 UTC  CROP  P21 P21_c02.jpg scan_box=335,2061,543,2241 size=700x606 on=page.jpg
2026-12-02 12:17:20 UTC  READINGS  places=15 letters=29 seen_sha256=1731f87d0121513d50c23da102b143ea39dc0cf7c85242dd45f74d45a0ec1541
2026-12-02 12:21:04 UTC  APPLY  places=15 changed=7 page_sha256=0fbe9a49c3365c3f9e9e5e00194ceb3fc82302a6847be1dfcfeb5a5a4631a85d answers_sha256=46c109d1df499820f2f61451d1f64de5a59685b63604978214aba07f41668d18 unknown_commands=0
2026-12-02 12:21:04 UTC  DONE  all conditions hold
2026-12-02 12:49:18 UTC  DONE  all conditions hold
```

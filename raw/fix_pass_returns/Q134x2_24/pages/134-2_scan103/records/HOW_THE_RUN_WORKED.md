# How the run worked: Q134x2_24_134-2_103

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_24_134-2_103

Page: cote 134-2, scan 103. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 7 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:09:22 UTC  PLACES  places=15 pictures=10 his=0 placed_by_map=38
2026-12-02 09:10:09 UTC  CROP  P01 P01_c01.jpg scan_box=641,217,713,297 size=630x700
2026-12-02 09:10:09 UTC  CROP  P03 P03_c01.jpg scan_box=901,187,981,312 size=448x700
2026-12-02 09:10:09 UTC  CROP  P05 P05_c01.jpg scan_box=1148,390,1209,443 size=700x608
2026-12-02 09:10:09 UTC  CROP  P10 P10_c01.jpg scan_box=182,743,252,808 size=700x650
2026-12-02 09:10:09 UTC  CROP  P12 P12_c01.jpg scan_box=754,867,850,928 size=700x445
2026-12-02 09:10:09 UTC  CROP  P13 P13_c01.jpg scan_box=420,912,495,978 size=700x616
2026-12-02 09:10:10 UTC  CROP  P14 P14_c01.jpg scan_box=1093,1042,1157,1095 size=700x580
2026-12-02 09:10:10 UTC  CROP  P17 P17_c01.jpg scan_box=486,1302,541,1363 size=631x700
2026-12-02 09:10:10 UTC  CROP  P18 P18_c01.jpg scan_box=842,1298,989,1360 size=700x295
2026-12-02 09:10:10 UTC  CROP  P21 P21_c01.jpg scan_box=1385,1464,1510,1523 size=700x330
2026-12-02 09:10:10 UTC  CROP  P25 P25_c01.jpg scan_box=953,1670,1071,1733 size=700x374
2026-12-02 09:10:10 UTC  CROP  P31 P31_c01.jpg scan_box=936,1992,1007,2056 size=700x631
2026-12-02 09:10:11 UTC  CROP  P36 P36_c01.jpg scan_box=634,2211,825,2272 size=700x224
2026-12-02 09:10:11 UTC  CROP  P38 P38_c01.jpg scan_box=745,2257,824,2327 size=700x620
2026-12-02 09:10:11 UTC  CROP  P38 P38_c02.jpg scan_box=1166,2259,1368,2330 size=700x246
2026-12-02 09:10:11 UTC  CROP  P39 P39_c01.jpg scan_box=0,482,251,981 size=352x700 on=page.jpg
2026-12-02 09:12:14 UTC  CROP  P38 P38_c03.jpg scan_box=869,2257,955,2321 size=700x521
2026-12-02 09:12:14 UTC  CROP  P39 P39_c02.jpg scan_box=79,490,160,602 size=506x700 on=page.jpg
2026-12-02 09:13:06 UTC  READINGS  places=15 letters=15 seen_sha256=e980680db469efa98ff5943f20cb19745f390ec37e36a69d0ddc528e32bfae3b
2026-12-02 09:16:03 UTC  APPLY  places=15 changed=11 page_sha256=55f8808e6ce6d7ae0edd876949b86165fd08c1a4590f32f7f50b7dc4111a02e3 answers_sha256=7883a3b78bc34d0a48b6fcdca0f87f9bc60a9a421001f903f9663c5a6d5a979e unknown_commands=0
2026-12-02 09:16:03 UTC  DONE  all conditions hold
2026-12-02 09:40:49 UTC  DONE  all conditions hold
```

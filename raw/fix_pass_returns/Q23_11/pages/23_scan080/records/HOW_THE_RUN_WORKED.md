# How the run worked: Q23_11_23_080

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_11_23_080

Page: cote 23, scan 80. Written by tools/done.py from out/progress.log, 2026-12-02 09:33:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:56:46 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=18
2026-12-02 08:57:43 UTC  CROP  P01 P01_c01.jpg scan_box=647,244,799,293 size=700x226
2026-12-02 08:57:43 UTC  CROP  P04 P04_c01.jpg scan_box=603,508,729,585 size=700x428
2026-12-02 08:57:43 UTC  CROP  P06 P06_c01.jpg scan_box=524,564,608,624 size=700x500
2026-12-02 08:57:44 UTC  CROP  P07 P07_c01.jpg scan_box=573,565,714,625 size=700x298
2026-12-02 08:57:44 UTC  CROP  P08 P08_c01.jpg scan_box=713,572,955,638 size=700x191
2026-12-02 08:57:45 UTC  CROP  P09 P09_c01.jpg scan_box=1026,572,1377,649 size=700x154
2026-12-02 08:57:45 UTC  CROP  P10 P10_c01.jpg scan_box=548,631,1084,731 size=700x131
2026-12-02 08:57:46 UTC  CROP  P11 P11_c01.jpg scan_box=546,778,839,838 size=700x143
2026-12-02 08:57:46 UTC  CROP  P12 P12_c01.jpg scan_box=173,871,447,1024 size=700x391
2026-12-02 08:57:46 UTC  CROP  P13 P13_c01.jpg scan_box=1085,1116,1403,1173 size=700x125
2026-12-02 08:57:47 UTC  CROP  P14 P14_c01.jpg scan_box=102,1167,349,1478 size=556x700
2026-12-02 08:57:47 UTC  CROP  P15 P15_c01.jpg scan_box=1356,1262,1515,1341 size=700x348
2026-12-02 08:57:47 UTC  CROP  P16 P16_c01.jpg scan_box=1522,1367,1668,1431 size=700x307
2026-12-02 08:57:48 UTC  CROP  P17 P17_c01.jpg scan_box=1463,1493,1623,1565 size=700x315
2026-12-02 08:57:48 UTC  CROP  P18 P18_c01.jpg scan_box=1361,1634,1520,1712 size=700x343
2026-12-02 08:59:13 UTC  CROP  P05 P05_c01.jpg scan_box=756,515,891,587 size=700x373
2026-12-02 08:59:13 UTC  CROP  P12 P12_c02.jpg scan_box=177,923,438,980 size=700x153
2026-12-02 08:59:14 UTC  CROP  P10 P10_c02.jpg scan_box=904,637,1063,729 size=700x405
2026-12-02 08:59:14 UTC  CROP  P09 P09_c02.jpg scan_box=1162,584,1377,645 size=700x199
2026-12-02 08:59:50 UTC  READINGS  places=16 letters=32 seen_sha256=9e085954ce111e3d103b72c552aa03e6af526555031515b32a17c1eb3f64f6e1
2026-12-02 09:00:40 UTC  CROP  P12 P12_c03.jpg scan_box=543,925,664,978 size=700x307
2026-12-02 09:01:44 UTC  APPLY  places=16 changed=10 page_sha256=3d455e8df4e5497e4ec840aa05a20eaec053bfd406149c0c89847cfac45cce1f answers_sha256=985133ca11adf6e7a6d2098244312ee8ebc060c06d0fbc824afb6676b1abf852 unknown_commands=0
2026-12-02 09:01:44 UTC  DONE  all conditions hold
2026-12-02 09:33:58 UTC  DONE  all conditions hold
```

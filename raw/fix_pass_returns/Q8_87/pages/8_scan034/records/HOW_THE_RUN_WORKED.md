# How the run worked: Q8_87_8_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q8_87_8_034

Page: cote 8, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 09:21:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:42:44 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=28
2026-12-02 08:44:00 UTC  CROP  P03 P03_c01.jpg scan_box=1238,301,1377,369 size=700x342
2026-12-02 08:44:00 UTC  CROP  P03 P03_c02.jpg scan_box=1430,288,1573,368 size=700x392
2026-12-02 08:44:00 UTC  CROP  P04 P04_c01.jpg scan_box=544,336,763,509 size=700x553
2026-12-02 08:44:01 UTC  CROP  P06 P06_c01.jpg scan_box=617,613,912,731 size=700x280
2026-12-02 08:44:01 UTC  CROP  P07 P07_c01.jpg scan_box=684,721,833,771 size=700x235
2026-12-02 08:44:01 UTC  CROP  P08 P08_c01.jpg scan_box=1175,660,1308,776 size=700x611
2026-12-02 08:44:01 UTC  CROP  P09 P09_c01.jpg scan_box=1497,716,1662,780 size=700x272
2026-12-02 08:44:01 UTC  CROP  P10 P10_c01.jpg scan_box=215,822,284,897 size=644x700
2026-12-02 08:44:02 UTC  CROP  P11 P11_c01.jpg scan_box=400,818,472,879 size=700x593
2026-12-02 08:44:02 UTC  CROP  P12 P12_c01.jpg scan_box=220,894,470,996 size=700x286
2026-12-02 08:44:02 UTC  CROP  P13 P13_c01.jpg scan_box=758,1031,893,1126 size=700x493
2026-12-02 08:44:02 UTC  CROP  P16 P16_c01.jpg scan_box=854,1248,1120,1324 size=700x200
2026-12-02 08:44:02 UTC  CROP  P18 P18_c01.jpg scan_box=909,1372,1234,1483 size=700x239
2026-12-02 08:44:02 UTC  CROP  P19 P19_c01.jpg scan_box=245,1195,556,1424 size=700x515
2026-12-02 08:44:03 UTC  CROP  P20 P20_c01.jpg scan_box=878,1499,1020,1566 size=700x330
2026-12-02 08:44:03 UTC  CROP  P22 P22_c01.jpg scan_box=285,1675,447,1758 size=700x359
2026-12-02 08:45:13 UTC  CROP  P12 P12_c02.jpg scan_box=480,878,885,976 size=700x169
2026-12-02 08:45:13 UTC  CROP  P10 P10_c02.jpg scan_box=1492,714,1666,788 size=700x298
2026-12-02 08:45:13 UTC  CROP  P01 P01_c01.jpg scan_box=214,140,396,207 size=700x258
2026-12-02 08:46:31 UTC  READINGS  places=16 letters=32 seen_sha256=f18ed46966cbf9510a1a26b829026c52514ba1004c3fe583d435eaa2cae8f0c1
2026-12-02 08:47:39 UTC  CROP  X01 X01_c01.jpg scan_box=1161,679,1380,791 size=700x358 on=G02
2026-12-02 08:47:40 UTC  CROP  P20 P20_c02.jpg scan_box=432,1059,645,1134 size=700x246 on=G03
2026-12-02 08:47:40 UTC  CROP  P16 P16_c02.jpg scan_box=481,1656,645,1708 size=700x222 on=G04
2026-12-02 08:49:15 UTC  APPLY  places=16 changed=5 page_sha256=5cb76c06997e5e1d14dca9240a5c978ab104addf5d3ff12fb546f1c9b2f16ada answers_sha256=cefc4563e574e5beac465e53574761823e4c94a8f9f2c750ad0afe19c1e7bf9d unknown_commands=0
2026-12-02 08:49:15 UTC  DONE  all conditions hold
2026-12-02 09:21:26 UTC  DONE  all conditions hold
```

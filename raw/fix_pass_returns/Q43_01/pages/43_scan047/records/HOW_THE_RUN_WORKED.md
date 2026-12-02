# How the run worked: Q43_01_43_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q43_01_43_047

Page: cote 43, scan 47. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:40:58 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=10
2026-12-02 08:42:20 UTC  CROP  P01 P01_c01.jpg scan_box=335,70,550,160 size=700x293
2026-12-02 08:42:20 UTC  CROP  P01 P01_c02.jpg scan_box=1186,17,1408,99 size=700x259
2026-12-02 08:42:21 UTC  CROP  P02 P02_c01.jpg scan_box=453,217,552,292 size=700x530
2026-12-02 08:42:22 UTC  CROP  P02 P02_c02.jpg scan_box=1137,209,1236,349 size=495x700
2026-12-02 08:42:22 UTC  CROP  P05 P05_c01.jpg scan_box=216,567,332,622 size=700x332
2026-12-02 08:42:23 UTC  CROP  P05 P05_c02.jpg scan_box=976,527,1450,651 size=700x183
2026-12-02 08:42:23 UTC  CROP  P07 P07_c01.jpg scan_box=631,781,929,902 size=700x284
2026-12-02 08:42:23 UTC  CROP  P07 P07_c02.jpg scan_box=1125,1011,1484,1281 size=700x526
2026-12-02 08:42:24 UTC  CROP  P08 P08_c01.jpg scan_box=698,1009,846,1061 size=700x246 on=G03
2026-12-02 08:42:24 UTC  CROP  P09 P09_c01.jpg scan_box=698,1061,881,1132 size=700x272 on=G03
2026-12-02 08:42:24 UTC  CROP  P10 P10_c01.jpg scan_box=811,999,983,1070 size=700x289 on=G03
2026-12-02 08:42:25 UTC  CROP  P11 P11_c01.jpg scan_box=353,1315,774,1422 size=700x178
2026-12-02 08:42:25 UTC  CROP  P12 P12_c01.jpg scan_box=420,1615,919,1786 size=700x240
2026-12-02 08:42:26 UTC  CROP  P13 P13_c01.jpg scan_box=257,1874,726,1973 size=700x148
2026-12-02 08:42:26 UTC  CROP  P13 P13_c02.jpg scan_box=1304,1869,1674,2123 size=700x481
2026-12-02 08:42:26 UTC  CROP  P14 P14_c01.jpg scan_box=1080,1643,1525,1756 size=700x178 on=G05
2026-12-02 08:43:42 UTC  READINGS  places=11 letters=20 seen_sha256=d5798576c170082ba878cad99297deefa98e2f255128230167adb7493f22c381
2026-12-02 08:46:27 UTC  CROP  P11 P11_c02.jpg scan_box=722,1446,781,1491 size=700x534
2026-12-02 08:48:15 UTC  APPLY  places=11 changed=10 page_sha256=0405c19d2d76375811e12bbf66a8bddf5086828bfd87ecf0b1429df04f92a8ce answers_sha256=5f6c34240d3f0629bcf2735e6dcdcf0e642cd157b18237d65a74f523c1dd4d32 unknown_commands=0
2026-12-02 08:48:15 UTC  DONE  all conditions hold
2026-12-02 09:01:28 UTC  DONE  all conditions hold
```

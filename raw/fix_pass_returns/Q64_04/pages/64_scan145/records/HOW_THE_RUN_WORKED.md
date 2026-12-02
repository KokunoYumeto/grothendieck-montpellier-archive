# How the run worked: Q64_04_64_145

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_04_64_145

Page: cote 64, scan 145. Written by tools/done.py from out/progress.log, 2026-12-02 13:41:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:17:30 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=17
2026-12-02 13:18:37 UTC  CROP  P01 P01_c01.jpg scan_box=518,332,728,414 size=700x273
2026-12-02 13:18:37 UTC  CROP  P02 P02_c01.jpg scan_box=486,579,568,646 size=700x572
2026-12-02 13:18:37 UTC  CROP  P03 P03_c01.jpg scan_box=999,539,1211,617 size=700x258
2026-12-02 13:18:37 UTC  CROP  P04 P04_c01.jpg scan_box=1365,539,1588,616 size=700x242
2026-12-02 13:18:38 UTC  CROP  P05 P05_c01.jpg scan_box=531,655,626,721 size=700x486
2026-12-02 13:18:38 UTC  CROP  P08 P08_c01.jpg scan_box=1151,590,1500,713 size=700x247
2026-12-02 13:18:38 UTC  CROP  P09 P09_c01.jpg scan_box=275,750,557,847 size=700x241
2026-12-02 13:18:38 UTC  CROP  P10 P10_c01.jpg scan_box=1038,1011,1157,1099 size=700x518
2026-12-02 13:18:38 UTC  CROP  P10 P10_c02.jpg scan_box=1418,1009,1616,1097 size=700x311
2026-12-02 13:18:39 UTC  CROP  P12 P12_c01.jpg scan_box=857,1377,1018,1430 size=700x230
2026-12-02 13:18:39 UTC  CROP  P13 P13_c01.jpg scan_box=476,1672,775,1808 size=700x318
2026-12-02 13:18:39 UTC  CROP  P16 P16_c01.jpg scan_box=478,1917,730,2022 size=700x292
2026-12-02 13:18:39 UTC  CROP  P17 P17_c01.jpg scan_box=555,2143,774,2253 size=700x352
2026-12-02 13:18:39 UTC  CROP  P17 P17_c02.jpg scan_box=1368,2086,1660,2339 size=700x607
2026-12-02 13:18:40 UTC  CROP  P17 P17_c03.jpg scan_box=276,2177,370,2249 size=700x536
2026-12-02 13:20:38 UTC  READINGS  places=12 letters=24 seen_sha256=8b8d269e3e4c985a3e3c3babcc92f0b845a062981a7da97f0c31cfec82100750
2026-12-02 13:22:33 UTC  CROP  P17 P17_c04.jpg scan_box=1491,2172,1535,2238 size=467x700
2026-12-02 13:24:07 UTC  APPLY  places=12 changed=3 page_sha256=d116c2fed29902776fb35db58fc71115f5078dc96f97a7e6c29293187f0e64b5 answers_sha256=9f9a05c27525d8538657505632a0742283d8e5fe5ea71b070e318ed95957647d unknown_commands=0
2026-12-02 13:24:07 UTC  DONE  all conditions hold
2026-12-02 13:41:12 UTC  DONE  all conditions hold
```

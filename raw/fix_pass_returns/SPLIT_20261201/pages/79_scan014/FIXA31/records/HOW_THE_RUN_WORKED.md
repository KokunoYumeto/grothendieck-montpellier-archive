# How the run worked: FIXA31_79_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA31_79_014

Page: cote 79, scan 14. Written by tools/done.py from out/progress.log, 2026-12-01 15:33:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:08:11 UTC  PLACES  places=8 pictures=6 his=0 placed_by_map=0
2026-12-01 11:08:42 UTC  CROP  P01 P01_c01.jpg scan_box=353,378,537,443 size=700x247
2026-12-01 11:08:42 UTC  CROP  P01 P01_c02.jpg scan_box=639,347,772,407 size=700x316
2026-12-01 11:08:42 UTC  CROP  P02 P02_c01.jpg scan_box=643,458,1041,535 size=700x135
2026-12-01 11:08:42 UTC  CROP  P03 P03_c01.jpg scan_box=352,690,534,758 size=700x262
2026-12-01 11:08:42 UTC  CROP  P04 P04_c01.jpg scan_box=834,657,954,738 size=700x472
2026-12-01 11:08:42 UTC  CROP  P05 P05_c01.jpg scan_box=538,1101,877,1257 size=700x322 on=page.jpg
2026-12-01 11:08:42 UTC  CROP  P05 P05_c02.jpg scan_box=861,1069,1611,1237 size=700x157 on=page.jpg
2026-12-01 11:08:42 UTC  CROP  P05 P05_c03.jpg scan_box=1023,1224,1339,1341 size=700x259 on=G04
2026-12-01 11:08:42 UTC  CROP  P06 P06_c01.jpg scan_box=788,1361,1011,1449 size=700x276 on=G05
2026-12-01 11:08:42 UTC  CROP  P07 P07_c01.jpg scan_box=580,1613,715,1715 size=700x529
2026-12-01 11:08:42 UTC  CROP  P07 P07_c02.jpg scan_box=943,1596,1215,1702 size=700x273
2026-12-01 11:08:42 UTC  CROP  P08 P08_c01.jpg scan_box=1154,2134,1441,2256 size=700x298
2026-12-01 11:09:39 UTC  READINGS  places=8 letters=14 seen_sha256=a80ca318f9fe845ef21fbf6a23fb6a2b19569295ed44bc283164128aae082540
2026-12-01 15:05:37 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=6
2026-12-01 15:06:29 UTC  READINGS  places=6 letters=10 seen_sha256=fbfe28143990aed7483486bc56cddc9a460801227046a7524a53c8f7720288de
2026-12-01 15:07:20 UTC  APPLY  places=6 changed=1 page_sha256=5c7e5abe04aabaadef7d4de6c5047f151718a646aa0ed2dd40e8a25de80bc516 answers_sha256=1b41df7df96ddb12b49f68797f16c2a10caf7fd12808da8a04ede11c4d4b35d4 unknown_commands=0
2026-12-01 15:07:24 UTC  DONE  all conditions hold
2026-12-01 15:33:41 UTC  DONE  all conditions hold
```

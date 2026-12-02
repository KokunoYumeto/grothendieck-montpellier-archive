# How the run worked: Q33_01_33_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_01_33_026

Page: cote 33, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:57:15 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=17
2026-12-02 11:58:37 UTC  CROP  P01 P01_c01.jpg scan_box=830,53,1209,148 size=700x175
2026-12-02 11:58:37 UTC  CROP  P02 P02_c01.jpg scan_box=992,163,1294,233 size=700x162
2026-12-02 11:58:37 UTC  CROP  P03 P03_c01.jpg scan_box=959,203,1093,326 size=700x643
2026-12-02 11:58:37 UTC  CROP  P03 P03_c02.jpg scan_box=1153,209,1403,343 size=700x375
2026-12-02 11:58:37 UTC  CROP  P04 P04_c01.jpg scan_box=1373,238,1618,384 size=700x417
2026-12-02 11:58:38 UTC  CROP  P05 P05_c01.jpg scan_box=537,355,783,484 size=700x367
2026-12-02 11:58:38 UTC  CROP  P05 P05_c02.jpg scan_box=877,344,1203,468 size=700x266
2026-12-02 11:58:38 UTC  CROP  P07 P07_c01.jpg scan_box=1123,505,1272,586 size=700x381
2026-12-02 11:58:38 UTC  CROP  P09 P09_c01.jpg scan_box=852,688,1359,781 size=700x128
2026-12-02 11:58:38 UTC  CROP  P14 P14_c01.jpg scan_box=1418,975,1506,1058 size=700x660
2026-12-02 11:58:38 UTC  CROP  P15 P15_c01.jpg scan_box=689,1516,1091,1625 size=700x190
2026-12-02 11:58:39 UTC  CROP  P16 P16_c01.jpg scan_box=1162,1526,1439,1628 size=700x258
2026-12-02 11:58:39 UTC  CROP  P18 P18_c01.jpg scan_box=26,223,356,439 size=700x458 on=page.jpg
2026-12-02 11:58:39 UTC  CROP  X01 X01_c01.jpg scan_box=787,1926,1533,2066 size=700x131 on=page.jpg
2026-12-02 11:58:39 UTC  CROP  X02 X02_c01.jpg scan_box=280,1903,795,2112 size=700x284 on=page.jpg
2026-12-02 12:00:04 UTC  READINGS  places=13 letters=24 seen_sha256=be260278ea2cf6750ea9c4a7c4bfea06f176405917c8abfd89bcf1fcf6ad0935
2026-12-02 12:01:22 UTC  CROP  P02 P02_c02.jpg scan_box=1141,164,1278,222 size=700x296
2026-12-02 12:01:22 UTC  CROP  X01 X01_c02.jpg scan_box=1222,1967,1484,2040 size=700x195 on=page.jpg
2026-12-02 12:02:57 UTC  APPLY  places=13 changed=5 page_sha256=5e1f9a2e750fc8622845a68780f293e4e4187768cd9c9d89756bb3cb74a543eb answers_sha256=78bd6c9d44bedd61d91b68b4b62d5d422b1dc2f04a288b376e4ea0194ec61f8d unknown_commands=0
2026-12-02 12:02:57 UTC  DONE  all conditions hold
2026-12-02 12:05:39 UTC  DONE  all conditions hold
```

# How the run worked: Q157x2_49_157-2_247

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_49_157-2_247

Page: cote 157-2, scan 247. Written by tools/done.py from out/progress.log, 2026-12-03 15:47:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:38:17 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=21
2026-12-03 15:39:10 UTC  CROP  P01 P01_c01.jpg scan_box=446,187,765,265 size=700x171
2026-12-03 15:39:10 UTC  CROP  P01 P01_c02.jpg scan_box=814,183,1114,251 size=700x159
2026-12-03 15:39:10 UTC  CROP  P03 P03_c01.jpg scan_box=1070,425,1383,520 size=700x212
2026-12-03 15:39:10 UTC  CROP  P04 P04_c01.jpg scan_box=1400,424,1461,493 size=619x700
2026-12-03 15:39:11 UTC  CROP  P05 P05_c01.jpg scan_box=630,616,711,702 size=659x700
2026-12-03 15:39:11 UTC  CROP  P07 P07_c01.jpg scan_box=925,1387,1341,1474 size=700x146
2026-12-03 15:39:11 UTC  CROP  P07 P07_c02.jpg scan_box=1246,1383,1466,1485 size=700x325
2026-12-03 15:39:11 UTC  CROP  P10 P10_c01.jpg scan_box=600,1592,963,1664 size=700x139
2026-12-03 15:39:12 UTC  CROP  P13 P13_c01.jpg scan_box=641,1843,733,1927 size=700x639
2026-12-03 15:39:12 UTC  CROP  P14 P14_c01.jpg scan_box=734,1822,1011,1910 size=700x222
2026-12-03 15:39:12 UTC  CROP  P16 P16_c01.jpg scan_box=1237,1927,1355,1995 size=700x403
2026-12-03 15:39:13 UTC  CROP  P19 P19_c01.jpg scan_box=403,2089,792,2204 size=700x207
2026-12-03 15:40:48 UTC  CROP  P07 P07_c03.jpg scan_box=962,1340,1460,1432 size=700x129
2026-12-03 15:41:45 UTC  READINGS  places=10 letters=10 seen_sha256=4ab55d394e781ef4a758bcf81cdc30447d035a9a103ff40ba93952bfe2151a9a
2026-12-03 15:45:58 UTC  APPLY  places=10 changed=8 page_sha256=6dcfe1f91158f0cfcf1b95798124f04376c438a6add8d00cf5b344ea778e651d answers_sha256=818f86245b0ac10f4a8720eefaa8ee8eaa6c94b3841004537de43b5be07c3a15 unknown_commands=0
2026-12-03 15:45:58 UTC  DONE  all conditions hold
2026-12-03 15:46:53 UTC  APPLY  places=10 changed=8 page_sha256=6dcfe1f91158f0cfcf1b95798124f04376c438a6add8d00cf5b344ea778e651d answers_sha256=bdf78ced23c5c30a6056b8e8b9d7c38e85b846efbe59a478def00231939606a6 unknown_commands=0
2026-12-03 15:46:53 UTC  DONE  all conditions hold
2026-12-03 15:47:10 UTC  DONE  all conditions hold
```

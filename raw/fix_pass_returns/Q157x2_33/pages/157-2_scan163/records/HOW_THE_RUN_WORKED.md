# How the run worked: Q157x2_33_157-2_163

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_33_157-2_163

Page: cote 157-2, scan 163. Written by tools/done.py from out/progress.log, 2026-12-03 18:41:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 3 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:35:33 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=21
2026-12-03 18:36:37 UTC  CROP  P01 P01_c01.jpg scan_box=879,74,965,141 size=700x545
2026-12-03 18:36:37 UTC  CROP  P03 P03_c01.jpg scan_box=1174,288,1269,349 size=700x449
2026-12-03 18:36:38 UTC  CROP  P04 P04_c01.jpg scan_box=1303,300,1478,374 size=700x296
2026-12-03 18:36:38 UTC  CROP  P05 P05_c01.jpg scan_box=352,564,422,645 size=605x700
2026-12-03 18:36:38 UTC  CROP  P06 P06_c01.jpg scan_box=1327,529,1427,604 size=700x525
2026-12-03 18:36:38 UTC  CROP  P07 P07_c01.jpg scan_box=329,637,663,718 size=700x170
2026-12-03 18:36:38 UTC  CROP  P09 P09_c01.jpg scan_box=883,749,1386,853 size=700x145
2026-12-03 18:36:38 UTC  CROP  P10 P10_c01.jpg scan_box=253,886,363,961 size=700x477
2026-12-03 18:36:38 UTC  CROP  P13 P13_c01.jpg scan_box=808,1052,922,1123 size=700x436
2026-12-03 18:36:39 UTC  CROP  P15 P15_c01.jpg scan_box=275,1254,707,1343 size=700x144
2026-12-03 18:36:39 UTC  CROP  P19 P19_c01.jpg scan_box=1335,1864,1626,1953 size=700x214
2026-12-03 18:36:39 UTC  CROP  P20 P20_c01.jpg scan_box=764,2083,831,2144 size=700x637
2026-12-03 18:36:39 UTC  CROP  P20 P20_c02.jpg scan_box=836,2063,1016,2165 size=700x397
2026-12-03 18:36:39 UTC  CROP  P22 P22_c01.jpg scan_box=29,549,329,901 size=597x700 on=G03
2026-12-03 18:36:39 UTC  CROP  P22 P22_c02.jpg scan_box=20,812,333,1198 size=568x700 on=G03
2026-12-03 18:38:13 UTC  READINGS  places=13 letters=13 seen_sha256=f33b40b4cc19977a7a3d9c1d317296ba890e418c4f2d6e4bd766e0ad02484859
2026-12-03 18:41:06 UTC  APPLY  places=13 changed=9 page_sha256=cf4d95dadd2a7faaaef5277fcc661809d62f9b52069d6b823ddc49092aca61a5 answers_sha256=e2a0eedbd3f46d6b1e13c57f9c1cdc6bae153e92b3f9f921941863b68367e012 unknown_commands=0
2026-12-03 18:41:06 UTC  DONE  all conditions hold
```

# How the run worked: Q157x1_18_157-1_091

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_18_157-1_091

Page: cote 157-1, scan 91. Written by tools/done.py from out/progress.log, 2026-12-03 19:01:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:50:04 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=19
2026-12-03 18:51:14 UTC  CROP  P01 P01_c01.jpg scan_box=529,116,655,217 size=700x561
2026-12-03 18:51:14 UTC  CROP  P02 P02_c01.jpg scan_box=1252,179,1399,320 size=700x671
2026-12-03 18:51:14 UTC  CROP  P03 P03_c01.jpg scan_box=407,367,649,495 size=700x370
2026-12-03 18:51:14 UTC  CROP  P05 P05_c01.jpg scan_box=1110,484,1402,567 size=700x199
2026-12-03 18:51:15 UTC  CROP  P10 P10_c01.jpg scan_box=603,1143,762,1226 size=700x365
2026-12-03 18:51:15 UTC  CROP  P10 P10_c02.jpg scan_box=1166,1090,1473,1169 size=700x180
2026-12-03 18:51:15 UTC  CROP  P12 P12_c01.jpg scan_box=1503,1496,1653,1589 size=700x434
2026-12-03 18:51:15 UTC  CROP  P14 P14_c01.jpg scan_box=1129,1822,1388,1950 size=700x346
2026-12-03 18:51:15 UTC  CROP  P15 P15_c01.jpg scan_box=296,2048,532,2132 size=700x249
2026-12-03 18:51:15 UTC  CROP  P16 P16_c01.jpg scan_box=1132,2030,1375,2136 size=700x305
2026-12-03 18:51:15 UTC  CROP  P17 P17_c01.jpg scan_box=430,2185,624,2279 size=700x339
2026-12-03 18:51:16 UTC  CROP  P18 P18_c01.jpg scan_box=1029,2137,1284,2225 size=700x242
2026-12-03 18:51:16 UTC  CROP  P19 P19_c01.jpg scan_box=262,2215,938,2335 size=700x124
2026-12-03 18:51:16 UTC  CROP  P20 P20_c01.jpg scan_box=51,1951,301,2220 size=651x700 on=G04
2026-12-03 18:52:57 UTC  CROP  P05 P05_c02.jpg scan_box=1115,499,1185,573 size=662x700
2026-12-03 18:52:57 UTC  CROP  P02 P02_c02.jpg scan_box=1252,185,1317,245 size=700x646
2026-12-03 18:54:21 UTC  READINGS  places=13 letters=13 seen_sha256=3e7cf6c9f96ae6ebfa8adfd83f4fb29b5199ac4cd164424e484f4932a0718f41
2026-12-03 18:58:41 UTC  CROP  P06 P06_c01.jpg scan_box=272,697,561,801 size=700x252
2026-12-03 18:58:41 UTC  CROP  X01 X01_c01.jpg scan_box=695,608,983,717 size=700x265 on=G01
2026-12-03 19:01:00 UTC  APPLY  places=13 changed=13 page_sha256=bf7759991797fac6cb34ad668da84b4d8ca833fa378add8259e92fbe5e573654 answers_sha256=9bf62037f3f588043a058dc775d87f2bf1c30d5b3205f4643d043ee74c7c8326 unknown_commands=0
2026-12-03 19:01:00 UTC  DONE  all conditions hold
2026-12-03 19:01:35 UTC  DONE  all conditions hold
```

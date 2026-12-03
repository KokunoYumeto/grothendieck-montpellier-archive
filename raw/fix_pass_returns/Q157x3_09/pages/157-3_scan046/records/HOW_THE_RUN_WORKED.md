# How the run worked: Q157x3_09_157-3_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_09_157-3_046

Page: cote 157-3, scan 46. Written by tools/done.py from out/progress.log, 2026-12-03 20:13:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:12:29 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=21
2026-12-03 20:12:39 UTC  CROP  P01 P01_c01.jpg scan_box=388,181,727,365 size=700x380
2026-12-03 20:12:39 UTC  CROP  P01 P01_c02.jpg scan_box=684,179,1101,385 size=700x346
2026-12-03 20:12:40 UTC  CROP  P02 P02_c01.jpg scan_box=631,455,1192,597 size=700x177
2026-12-03 20:12:40 UTC  CROP  P03 P03_c01.jpg scan_box=750,573,848,672 size=693x700
2026-12-03 20:12:40 UTC  CROP  P04 P04_c01.jpg scan_box=931,531,1210,649 size=700x296
2026-12-03 20:12:40 UTC  CROP  P05 P05_c01.jpg scan_box=389,663,701,778 size=700x258
2026-12-03 20:12:40 UTC  CROP  P09 P09_c01.jpg scan_box=741,971,879,1071 size=700x507
2026-12-03 20:12:40 UTC  CROP  P15 P15_c01.jpg scan_box=376,1915,588,2039 size=700x409
2026-12-03 20:12:40 UTC  CROP  P19 P19_c01.jpg scan_box=1114,2110,1397,2240 size=700x322
2026-12-03 20:12:40 UTC  CROP  P20 P20_c01.jpg scan_box=421,2264,559,2341 size=700x391
2026-12-03 20:12:40 UTC  CROP  X01 X01_c01.jpg scan_box=651,825,1210,949 size=700x155 on=G02
2026-12-03 20:12:57 UTC  READINGS  places=9 letters=9 seen_sha256=314b0e3ca2b5a2c0c0431306e7145e4373bd4ef917851741fc4570eaada9f648
2026-12-03 20:13:37 UTC  APPLY  places=9 changed=8 page_sha256=6f29a9d1a4bd52905147c6740553a59a88dfd5b43339d1208fd59dcc41db73da answers_sha256=caf5efb20e03edac3b533cf32e860da000dd066da9e1a5d5e4ab12b58c28b31b unknown_commands=0
2026-12-03 20:13:37 UTC  DONE  all conditions hold
2026-12-03 20:13:59 UTC  DONE  all conditions hold
```

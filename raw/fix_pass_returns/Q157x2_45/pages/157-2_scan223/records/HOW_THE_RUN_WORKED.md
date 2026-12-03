# How the run worked: Q157x2_45_157-2_223

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_45_157-2_223

Page: cote 157-2, scan 223. Written by tools/done.py from out/progress.log, 2026-12-03 18:13:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:10:11 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=22
2026-12-03 18:11:09 UTC  CROP  P03 P03_c01.jpg scan_box=524,414,626,481 size=700x460
2026-12-03 18:11:09 UTC  CROP  P06 P06_c01.jpg scan_box=1302,771,1441,856 size=700x428 on=G03
2026-12-03 18:11:09 UTC  CROP  P10 P10_c01.jpg scan_box=1246,938,1359,1030 size=700x570
2026-12-03 18:11:10 UTC  CROP  P11 P11_c01.jpg scan_box=437,1131,588,1203 size=700x334
2026-12-03 18:11:10 UTC  CROP  P13 P13_c01.jpg scan_box=1197,1157,1278,1260 size=550x700
2026-12-03 18:11:10 UTC  CROP  P14 P14_c01.jpg scan_box=467,1323,700,1415 size=700x276
2026-12-03 18:11:10 UTC  CROP  P17 P17_c01.jpg scan_box=583,1869,898,1988 size=700x264
2026-12-03 18:11:10 UTC  CROP  P20 P20_c01.jpg scan_box=830,2103,1053,2217 size=700x358
2026-12-03 18:11:11 UTC  CROP  X01 X01_c01.jpg scan_box=344,502,483,594 size=700x463 on=G02
2026-12-03 18:11:48 UTC  READINGS  places=8 letters=8 seen_sha256=7837b53d6f375a393ccb21b504f6ec157736501ef7e5cfd0798d3e473d7d984a
2026-12-03 18:13:59 UTC  APPLY  places=8 changed=7 page_sha256=9cea13c9aab49739520b88cc67615bea5ff1a54526218b8d5a7824030197ebe2 answers_sha256=0ac98040b3425086e604004f8f685d65623d34ce3c71f0d1cc628da2b976b9c7 unknown_commands=0
2026-12-03 18:13:59 UTC  DONE  all conditions hold
```

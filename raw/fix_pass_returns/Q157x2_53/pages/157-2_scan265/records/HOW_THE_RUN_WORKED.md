# How the run worked: Q157x2_53_157-2_265

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_53_157-2_265

Page: cote 157-2, scan 265. Written by tools/done.py from out/progress.log, 2026-12-03 16:20:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:58:20 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=26
2026-12-03 15:59:17 UTC  CROP  P01 P01_c01.jpg scan_box=242,73,870,206 size=700x148
2026-12-03 15:59:18 UTC  CROP  P04 P04_c01.jpg scan_box=692,394,777,451 size=700x469
2026-12-03 15:59:18 UTC  CROP  P04 P04_c02.jpg scan_box=804,392,889,450 size=700x478
2026-12-03 15:59:19 UTC  CROP  P05 P05_c01.jpg scan_box=208,534,517,607 size=700x165
2026-12-03 15:59:19 UTC  CROP  P10 P10_c01.jpg scan_box=735,683,851,748 size=700x392
2026-12-03 15:59:20 UTC  CROP  P11 P11_c01.jpg scan_box=1025,755,1172,827 size=700x343
2026-12-03 15:59:20 UTC  CROP  P12 P12_c01.jpg scan_box=962,1063,1039,1127 size=700x582
2026-12-03 15:59:21 UTC  CROP  P13 P13_c01.jpg scan_box=881,1172,1043,1240 size=700x294
2026-12-03 15:59:21 UTC  CROP  P18 P18_c01.jpg scan_box=1113,1829,1445,1951 size=700x257
2026-12-03 15:59:22 UTC  CROP  P19 P19_c01.jpg scan_box=241,1997,323,2069 size=700x615
2026-12-03 15:59:23 UTC  CROP  P22 P22_c01.jpg scan_box=1448,2050,1567,2125 size=700x441
2026-12-03 15:59:23 UTC  CROP  P24 P24_c01.jpg scan_box=1003,2113,1478,2212 size=700x146
2026-12-03 16:01:31 UTC  READINGS  places=11 letters=11 seen_sha256=722090a9b56df1b9be461092586485a75642f1ed7fb9f8325cd953b11b62f4ac
2026-12-03 16:03:04 UTC  CROP  X01 X01_c01.jpg scan_box=190,250,456,338 size=700x232 on=G01
2026-12-03 16:04:29 UTC  APPLY  places=11 changed=10 page_sha256=198a73b7d62e84a2f95e3545f67d95e7fcf5516a64df3900688793ef26be3324 answers_sha256=5eadf214b8549bf7cfb16a0119d942af866587052420b4629064476bcc1517b0 unknown_commands=0
2026-12-03 16:04:29 UTC  DONE  all conditions hold
2026-12-03 16:20:53 UTC  DONE  all conditions hold
```

# How the run worked: Q157x5_73_157-5_365

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_73_157-5_365

Page: cote 157-5, scan 365. Written by tools/done.py from out/progress.log, 2026-12-03 17:23:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:19:56 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=20
2026-12-03 17:20:31 UTC  CROP  P01 P01_c01.jpg scan_box=478,96,748,193 size=700x251
2026-12-03 17:20:31 UTC  CROP  P02 P02_c01.jpg scan_box=625,495,726,614 size=594x700
2026-12-03 17:20:31 UTC  CROP  P08 P08_c01.jpg scan_box=1137,1074,1391,1193 size=700x328
2026-12-03 17:20:32 UTC  CROP  P09 P09_c01.jpg scan_box=215,1357,350,1454 size=700x503
2026-12-03 17:20:32 UTC  CROP  P11 P11_c01.jpg scan_box=1373,1310,1567,1401 size=700x328
2026-12-03 17:20:32 UTC  CROP  P15 P15_c01.jpg scan_box=217,1804,597,1949 size=700x267
2026-12-03 17:20:32 UTC  CROP  P16 P16_c01.jpg scan_box=424,1982,566,2052 size=700x345
2026-12-03 17:20:32 UTC  CROP  P18 P18_c01.jpg scan_box=1121,2006,1302,2097 size=700x352
2026-12-03 17:20:32 UTC  CROP  P18 P18_c02.jpg scan_box=1312,1995,1506,2093 size=700x354
2026-12-03 17:21:06 UTC  CROP  P18 P18_c03.jpg scan_box=1017,2033,1108,2112 size=700x608
2026-12-03 17:21:35 UTC  READINGS  places=8 letters=8 seen_sha256=9b780ffc140c1ef6ff05638ed626dca354d19450b4c8b56726ca781fb80b5146
2026-12-03 17:22:44 UTC  CROP  X01 X01_c01.jpg scan_box=214,766,502,925 size=700x386 on=G02
2026-12-03 17:23:31 UTC  APPLY  places=8 changed=7 page_sha256=6b090a96a2da045fb086083aa6eda3fcdb2dfff0e8d2008958365d12df939070 answers_sha256=19da7832b4c57fcc794d06b9652aded084aee0080285a14ffcbb974d5240a119 unknown_commands=0
2026-12-03 17:23:31 UTC  DONE  all conditions hold
```

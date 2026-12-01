# How the run worked: R83_07_83_106

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R83_07_83_106

Page: cote 83, scan 106. Written by tools/done.py from out/progress.log, 2026-12-01 18:11:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:51:24 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=12
2026-12-01 17:52:10 UTC  CROP  P01 P01_c01.jpg scan_box=541,90,928,184 size=700x170
2026-12-01 17:52:11 UTC  CROP  P02 P02_c01.jpg scan_box=765,229,1023,370 size=700x383
2026-12-01 17:52:11 UTC  CROP  P02 P02_c02.jpg scan_box=1140,228,1400,345 size=700x315
2026-12-01 17:52:12 UTC  CROP  P05 P05_c01.jpg scan_box=1162,812,1460,893 size=700x190
2026-12-01 17:52:12 UTC  CROP  P07 P07_c01.jpg scan_box=358,1047,456,1134 size=700x621
2026-12-01 17:52:12 UTC  CROP  P08 P08_c01.jpg scan_box=479,1015,590,1108 size=700x586
2026-12-01 17:52:13 UTC  CROP  P09 P09_c01.jpg scan_box=777,1245,1031,1340 size=700x262
2026-12-01 17:52:13 UTC  CROP  P10 P10_c01.jpg scan_box=251,1356,435,1481 size=700x476
2026-12-01 17:52:13 UTC  CROP  P12 P12_c01.jpg scan_box=231,1596,476,1678 size=700x234
2026-12-01 17:52:13 UTC  CROP  P16 P16_c01.jpg scan_box=654,2095,715,2178 size=514x700
2026-12-01 17:52:14 UTC  CROP  P17 P17_c01.jpg scan_box=836,2050,1192,2185 size=700x265
2026-12-01 17:52:14 UTC  CROP  P18 P18_c01.jpg scan_box=265,2243,723,2341 size=700x150
2026-12-01 17:52:14 UTC  CROP  P19 P19_c01.jpg scan_box=265,2302,468,2356 size=700x186
2026-12-01 17:53:02 UTC  READINGS  places=12 letters=24 seen_sha256=03970db4eec7e0a7b91564bd1452e0c65085ae0334ba637b9805558d625db5de
2026-12-01 17:54:09 UTC  APPLY  places=12 changed=3 page_sha256=523dc1a7132a3a50dce061e213d919211b5ab4c2cc52a9e2d9f44c899cb7f0c0 answers_sha256=4e4df893d3f90dd5f2b71832a5a77ae2c9ce047f16b259cc5172f4d5b4824fb6 unknown_commands=0
2026-12-01 17:54:09 UTC  DONE  all conditions hold
2026-12-01 18:10:42 UTC  READINGS  places=12 letters=24 seen_sha256=c8fefc4b53d631d048d23e0b5a9ec743abb457acc7e61179520d596c976d6a2b
2026-12-01 18:10:42 UTC  APPLY  places=12 changed=3 page_sha256=523dc1a7132a3a50dce061e213d919211b5ab4c2cc52a9e2d9f44c899cb7f0c0 answers_sha256=4e4df893d3f90dd5f2b71832a5a77ae2c9ce047f16b259cc5172f4d5b4824fb6 unknown_commands=0
2026-12-01 18:10:42 UTC  DONE  all conditions hold
2026-12-01 18:11:17 UTC  DONE  all conditions hold
```

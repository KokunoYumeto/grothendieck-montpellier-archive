# How the run worked: Q31_10_31_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_10_31_017

Page: cote 31, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 13:35:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:01:55 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=13
2026-12-02 13:04:22 UTC  CROP  P01 P01_c01.jpg scan_box=995,78,1163,150 size=700x300
2026-12-02 13:04:22 UTC  CROP  P02 P02_c01.jpg scan_box=612,152,902,262 size=700x266
2026-12-02 13:04:23 UTC  CROP  P03 P03_c01.jpg scan_box=498,386,689,484 size=700x359
2026-12-02 13:04:24 UTC  CROP  P03 P03_c02.jpg scan_box=740,364,1324,522 size=700x189
2026-12-02 13:04:24 UTC  CROP  P05 P05_c01.jpg scan_box=756,589,1073,737 size=700x327
2026-12-02 13:04:25 UTC  CROP  P06 P06_c01.jpg scan_box=869,632,1264,742 size=700x195
2026-12-02 13:04:25 UTC  CROP  P07 P07_c01.jpg scan_box=275,745,962,859 size=700x116
2026-12-02 13:04:25 UTC  CROP  P08 P08_c01.jpg scan_box=466,844,783,925 size=700x179
2026-12-02 13:04:26 UTC  CROP  P09 P09_c01.jpg scan_box=855,826,1096,927 size=700x293
2026-12-02 13:04:26 UTC  CROP  P10 P10_c01.jpg scan_box=411,1142,714,1291 size=700x344 on=G03
2026-12-02 13:04:27 UTC  CROP  P10 P10_c02.jpg scan_box=780,1135,1269,1285 size=700x215 on=G03
2026-12-02 13:04:28 UTC  CROP  P10 P10_c03.jpg scan_box=1272,1126,1617,1357 size=700x469 on=G03
2026-12-02 13:04:28 UTC  CROP  P11 P11_c01.jpg scan_box=309,1399,709,1495 size=700x168 on=G03
2026-12-02 13:04:28 UTC  CROP  P12 P12_c01.jpg scan_box=599,1457,1084,1600 size=700x206 on=page.jpg
2026-12-02 13:04:29 UTC  CROP  P13 P13_c01.jpg scan_box=316,1638,459,1722 size=700x411
2026-12-02 13:05:29 UTC  CROP  P10 P10_c04.jpg scan_box=1490,1111,1691,1238 size=700x442 on=page.jpg
2026-12-02 13:06:21 UTC  READINGS  places=12 letters=24 seen_sha256=dd63ae4a2730e39a20702e88d4cd88d58cda03cfce59b4e45b718b9634a38c20
2026-12-02 13:08:00 UTC  CROP  X01 X01_c01.jpg scan_box=1498,82,1580,147 size=700x555 on=G01
2026-12-02 13:08:01 UTC  CROP  X02 X02_c01.jpg scan_box=623,910,1356,1016 size=700x101 on=G03
2026-12-02 13:10:04 UTC  APPLY  places=12 changed=9 page_sha256=6d4366b2bd08eccd2afe5e8884878b0690bb8650126651245cafdb064109186c answers_sha256=7b3370352624b42aea17a4268c33758c6003040498461c78304117f5e183936f unknown_commands=0
2026-12-02 13:10:05 UTC  DONE  all conditions hold
2026-12-02 13:33:32 UTC  APPLY  places=12 changed=9 page_sha256=6d4366b2bd08eccd2afe5e8884878b0690bb8650126651245cafdb064109186c answers_sha256=577b827e834682e372febeaf1b2344ff1383ca61604adc176746efbb06ee7190 unknown_commands=0
2026-12-02 13:33:32 UTC  DONE  all conditions hold
2026-12-02 13:34:32 UTC  DONE  all conditions hold
2026-12-02 13:35:00 UTC  DONE  all conditions hold
```

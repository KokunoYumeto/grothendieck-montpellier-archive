# How the run worked: Q85_11_85_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_11_85_057

Page: cote 85, scan 57. Written by tools/done.py from out/progress.log, 2026-12-02 12:47:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:09:21 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=18
2026-12-02 12:10:58 UTC  CROP  P01 P01_c01.jpg scan_box=455,204,997,299 size=700x123
2026-12-02 12:10:59 UTC  CROP  P02 P02_c01.jpg scan_box=750,477,959,543 size=700x221
2026-12-02 12:10:59 UTC  CROP  P03 P03_c01.jpg scan_box=1158,452,1485,535 size=700x178
2026-12-02 12:10:59 UTC  CROP  P04 P04_c01.jpg scan_box=303,867,860,969 size=700x128
2026-12-02 12:10:59 UTC  CROP  P06 P06_c01.jpg scan_box=834,1107,1016,1172 size=700x250
2026-12-02 12:10:59 UTC  CROP  P07 P07_c01.jpg scan_box=348,1298,797,1369 size=700x111
2026-12-02 12:11:00 UTC  CROP  P08 P08_c01.jpg scan_box=1450,1371,1540,1446 size=700x583
2026-12-02 12:11:00 UTC  CROP  P09 P09_c01.jpg scan_box=376,1465,685,1570 size=700x238
2026-12-02 12:11:00 UTC  CROP  P13 P13_c01.jpg scan_box=908,1686,1103,1764 size=700x280
2026-12-02 12:11:00 UTC  CROP  P14 P14_c01.jpg scan_box=1167,1638,1487,1729 size=700x199
2026-12-02 12:11:01 UTC  CROP  P16 P16_c01.jpg scan_box=415,1871,645,1934 size=700x192
2026-12-02 12:11:01 UTC  CROP  P18 P18_c01.jpg scan_box=1277,2285,1504,2343 size=700x179
2026-12-02 12:11:55 UTC  CROP  P03 P03_c02.jpg scan_box=702,567,1268,688 size=700x150
2026-12-02 12:12:54 UTC  READINGS  places=12 letters=24 seen_sha256=d1dd6423c7ac1d58a2ff145b2909c7aad144ec7b8553e97c984352662216eba8
2026-12-02 12:14:44 UTC  CROP  P04 P04_c02.jpg scan_box=1406,457,1496,512 size=700x428
2026-12-02 12:16:31 UTC  APPLY  places=12 changed=5 page_sha256=d65f90749e544bf7bf8443aeb61feaccac5738e2aa3ceb328425494780444220 answers_sha256=9dd53b5363d1cb2aead653f77df6c4b32977ce6927cc76e83f885d2de90493b1 unknown_commands=0
2026-12-02 12:16:31 UTC  DONE  all conditions hold
2026-12-02 12:47:58 UTC  DONE  all conditions hold
```

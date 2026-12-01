# How the run worked: FIXS15_34_127

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS15_34_127

Page: cote 34, scan 127. Written by tools/done.py from out/progress.log, 2026-12-01 15:20:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:10:56 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=6
2026-12-01 15:11:14 UTC  CROP  P01 P01_c01.jpg scan_box=880,30,1004,132 size=700x576
2026-12-01 15:11:14 UTC  CROP  P08 P08_c01.jpg scan_box=879,196,1077,285 size=700x315
2026-12-01 15:11:14 UTC  CROP  P17 P17_c01.jpg scan_box=620,771,850,832 size=700x186
2026-12-01 15:11:14 UTC  CROP  P20 P20_c01.jpg scan_box=641,1063,915,1157 size=700x240
2026-12-01 15:11:14 UTC  CROP  P33 P33_c01.jpg scan_box=1475,1920,1610,1978 size=700x301
2026-12-01 15:11:14 UTC  CROP  P36 P36_c01.jpg scan_box=880,2056,977,2121 size=700x469
2026-12-01 15:11:33 UTC  READINGS  places=6 letters=9 seen_sha256=50c13896b48ee1b97811bdf727f4f38e30ddd130dc55a97e06aa304a99a95553
2026-12-01 15:11:47 UTC  CROP  P17 P17_c02.jpg scan_box=629,759,842,853 size=700x309
2026-12-01 15:11:47 UTC  CROP  P33 P33_c02.jpg scan_box=1475,1899,1633,1976 size=700x341
2026-12-01 15:12:21 UTC  APPLY  places=6 changed=2 page_sha256=7541529bba0586c50f52f748a49b165de1304946e5a5139d80a986ef30df55b7 answers_sha256=077a6439906e2b26d10029168d8ad776ff4438b57a0a4c2830b796e5485bbe5a unknown_commands=0
2026-12-01 15:12:24 UTC  DONE  all conditions hold
2026-12-01 15:20:39 UTC  DONE  all conditions hold
```

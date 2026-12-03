# How the run worked: Q157x4_63_157-4_315

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_63_157-4_315

Page: cote 157-4, scan 315. Written by tools/done.py from out/progress.log, 2026-12-03 15:54:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| changed, without a close-up | 1 |
| kept, on a close-up | 3 |

Changed without a close-up: P17 (none (G02 x0.53)).

## The log

```
2026-12-03 15:45:17 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=23
2026-12-03 15:47:04 UTC  CROP  P02 P02_c01.jpg scan_box=1302,84,1501,201 size=700x412
2026-12-03 15:47:05 UTC  CROP  P03 P03_c01.jpg scan_box=909,197,1158,294 size=700x273
2026-12-03 15:47:05 UTC  CROP  P05 P05_c01.jpg scan_box=461,395,938,524 size=700x189
2026-12-03 15:47:05 UTC  CROP  P07 P07_c01.jpg scan_box=372,730,592,830 size=700x318
2026-12-03 15:47:05 UTC  CROP  P09 P09_c01.jpg scan_box=1102,873,1246,966 size=700x452
2026-12-03 15:47:06 UTC  CROP  P11 P11_c01.jpg scan_box=1060,974,1174,1093 size=671x700
2026-12-03 15:47:06 UTC  CROP  P14 P14_c01.jpg scan_box=310,1380,977,1616 size=700x248
2026-12-03 15:47:06 UTC  CROP  P14 P14_c02.jpg scan_box=967,1344,1663,1533 size=700x190
2026-12-03 15:47:07 UTC  CROP  P16 P16_c01.jpg scan_box=945,1436,1117,1567 size=700x533
2026-12-03 15:47:07 UTC  CROP  P18 P18_c01.jpg scan_box=357,1689,445,1755 size=700x525 on=G03
2026-12-03 15:47:07 UTC  CROP  P22 P22_c01.jpg scan_box=1474,1932,1665,2032 size=700x366
2026-12-03 15:47:07 UTC  CROP  P24 P24_c01.jpg scan_box=7,15,599,431 size=700x492
2026-12-03 15:47:08 UTC  CROP  P24 P24_c02.jpg scan_box=3,374,419,766 size=700x660
2026-12-03 15:47:52 UTC  CROP  P16 P16_c02.jpg scan_box=933,1501,1231,1612 size=700x261
2026-12-03 15:47:53 UTC  CROP  P15 P15_c01.jpg scan_box=557,1499,817,1639 size=700x377
2026-12-03 15:49:51 UTC  READINGS  places=13 letters=13 seen_sha256=06e71626ad0863c3913cf1501a43fd1bd6d6304b58035424afa44d3678dac651
2026-12-03 15:52:02 UTC  CROP  X01 X01_c01.jpg scan_box=700,499,800,588 size=700x623 on=G01
2026-12-03 15:52:02 UTC  CROP  X02 X02_c01.jpg scan_box=1275,613,1525,742 size=700x361 on=G02
2026-12-03 15:52:03 UTC  CROP  X03 X03_c01.jpg scan_box=1047,1161,1287,1271 size=700x321 on=G02
2026-12-03 15:54:03 UTC  APPLY  places=13 changed=13 page_sha256=91cdbab075a4d946d347c40af9cb4efd5d19dade619d1bc89b52fa332a0f8ff2 answers_sha256=0e912688889702e5c4ed3344cbabcacefe0dfd3df6314eaa2fdd17fae2f175b2 unknown_commands=0
2026-12-03 15:54:03 UTC  DONE  all conditions hold
```

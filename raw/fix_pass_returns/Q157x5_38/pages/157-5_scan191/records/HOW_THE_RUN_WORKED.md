# How the run worked: Q157x5_38_157-5_191

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_38_157-5_191

Page: cote 157-5, scan 191. Written by tools/done.py from out/progress.log, 2026-12-03 15:52:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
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

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:45:02 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=23
2026-12-03 15:46:11 UTC  CROP  P01 P01_c01.jpg scan_box=361,86,589,175 size=700x273
2026-12-03 15:46:12 UTC  CROP  P02 P02_c01.jpg scan_box=989,271,1656,400 size=700x135
2026-12-03 15:46:13 UTC  CROP  P03 P03_c01.jpg scan_box=790,415,1008,539 size=700x398
2026-12-03 15:46:13 UTC  CROP  P03 P03_c02.jpg scan_box=1005,391,1261,533 size=700x388
2026-12-03 15:46:14 UTC  CROP  P07 P07_c01.jpg scan_box=405,977,1069,1064 size=700x92
2026-12-03 15:46:14 UTC  CROP  P07 P07_c02.jpg scan_box=1050,943,1627,1036 size=700x113
2026-12-03 15:46:15 UTC  CROP  P09 P09_c01.jpg scan_box=266,1213,861,1308 size=700x112
2026-12-03 15:46:16 UTC  CROP  P12 P12_c01.jpg scan_box=470,1441,1058,1529 size=700x105
2026-12-03 15:46:18 UTC  CROP  P16 P16_c01.jpg scan_box=587,1660,968,1815 size=700x285
2026-12-03 15:46:19 UTC  CROP  P17 P17_c01.jpg scan_box=300,1832,569,1900 size=700x177 on=G04
2026-12-03 15:46:20 UTC  CROP  P18 P18_c01.jpg scan_box=590,1880,686,1957 size=700x561 on=G04
2026-12-03 15:46:21 UTC  CROP  P24 P24_c01.jpg scan_box=26,221,377,651 size=571x700 on=G01
2026-12-03 15:46:22 UTC  CROP  P25 P25_c01.jpg scan_box=22,939,372,1347 size=600x700 on=G02
2026-12-03 15:46:23 UTC  CROP  P25 P25_c02.jpg scan_box=137,748,489,1057 size=700x614 on=G02
2026-12-03 15:49:06 UTC  READINGS  places=11 letters=11 seen_sha256=100a4aedd4ff2a16ef1352032b2724b6a95a0d17ecf6126532eafa1e682b787f
2026-12-03 15:52:38 UTC  APPLY  places=11 changed=7 page_sha256=41285c5083dfba36a424fd2b2ff4dab7cce1b8d00b5aa817473427053537127c answers_sha256=a918791a0284fba228bb686d06fff4ea61746d9625fcf17eec8968d82a30315b unknown_commands=0
2026-12-03 15:52:38 UTC  DONE  all conditions hold
```

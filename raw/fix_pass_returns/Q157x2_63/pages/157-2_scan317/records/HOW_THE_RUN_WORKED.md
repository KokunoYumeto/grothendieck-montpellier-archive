# How the run worked: Q157x2_63_157-2_317

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_63_157-2_317

Page: cote 157-2, scan 317. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:52:21 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=20
2026-12-03 15:53:40 UTC  CROP  P02 P02_c01.jpg scan_box=1142,176,1493,258 size=700x164
2026-12-03 15:53:40 UTC  CROP  P03 P03_c01.jpg scan_box=351,281,448,350 size=700x498
2026-12-03 15:53:41 UTC  CROP  P05 P05_c01.jpg scan_box=1365,678,1499,754 size=700x397
2026-12-03 15:53:41 UTC  CROP  P07 P07_c01.jpg scan_box=662,1307,794,1410 size=700x546
2026-12-03 15:53:41 UTC  CROP  P10 P10_c01.jpg scan_box=395,1649,489,1738 size=700x663
2026-12-03 15:53:41 UTC  CROP  P11 P11_c01.jpg scan_box=738,1602,1080,1720 size=700x242
2026-12-03 15:53:42 UTC  CROP  P14 P14_c01.jpg scan_box=531,1844,779,1955 size=700x313 on=G05
2026-12-03 15:53:42 UTC  CROP  P14 P14_c02.jpg scan_box=1177,1735,1447,1854 size=700x309 on=G05
2026-12-03 15:53:42 UTC  CROP  P15 P15_c01.jpg scan_box=465,1915,824,2053 size=700x269
2026-12-03 15:53:42 UTC  CROP  P15 P15_c02.jpg scan_box=808,1851,1081,1954 size=700x264
2026-12-03 15:53:42 UTC  CROP  P16 P16_c01.jpg scan_box=917,1914,1116,2000 size=700x303
2026-12-03 15:53:43 UTC  CROP  P17 P17_c01.jpg scan_box=594,2034,912,2136 size=700x225
2026-12-03 15:53:43 UTC  CROP  P17 P17_c02.jpg scan_box=1269,1986,1574,2114 size=700x294
2026-12-03 15:53:43 UTC  CROP  P17 P17_c03.jpg scan_box=1263,2115,1502,2227 size=700x328
2026-12-03 15:53:43 UTC  CROP  P19 P19_c01.jpg scan_box=857,2199,1058,2285 size=700x300
2026-12-03 15:53:44 UTC  CROP  P20 P20_c01.jpg scan_box=1104,2205,1542,2293 size=700x141
2026-12-03 15:53:44 UTC  CROP  X01 X01_c01.jpg scan_box=509,1009,777,1096 size=700x227 on=G03
2026-12-03 15:55:28 UTC  READINGS  places=12 letters=12 seen_sha256=59dd90c56d83ec018085b55bb02ab9cb0c709a7753495f0ab89065e293fdafe5
2026-12-03 15:56:37 UTC  CROP  P14 P14_c03.jpg scan_box=247,1853,320,1921 size=700x652 on=G05
2026-12-03 15:56:37 UTC  CROP  X02 X02_c01.jpg scan_box=763,907,1061,988 size=700x190 on=G03
2026-12-03 15:59:27 UTC  CROP  X03 X03_c01.jpg scan_box=261,1031,503,1122 size=700x263 on=G03
2026-12-03 16:01:22 UTC  APPLY  places=12 changed=10 page_sha256=dd36fb54f24f0f65f6d34dd76282f30eb6c68f200de4da361cfcec75b102a3ee answers_sha256=4c195ff4be05c317b6aa9e2c48334c64173e9ab79849e66d1592a8b696cb39fb unknown_commands=0
2026-12-03 16:01:23 UTC  DONE  all conditions hold
2026-12-03 16:01:52 UTC  DONE  all conditions hold
```

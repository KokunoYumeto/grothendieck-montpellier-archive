# How the run worked: Q157x3_58_157-3_288

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_58_157-3_288

Page: cote 157-3, scan 288. Written by tools/done.py from out/progress.log, 2026-12-03 20:15:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:09:22 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=13
2026-12-03 20:09:38 UTC  CROP  P02 P02_c01.jpg scan_box=443,319,667,455 size=700x425 on=page.jpg
2026-12-03 20:09:38 UTC  CROP  P02 P02_c02.jpg scan_box=834,175,1146,439 size=700x592 on=page.jpg
2026-12-03 20:09:38 UTC  CROP  P05 P05_c01.jpg scan_box=424,955,708,1041 size=700x212
2026-12-03 20:09:38 UTC  CROP  P05 P05_c02.jpg scan_box=1050,914,1552,1006 size=700x128
2026-12-03 20:09:38 UTC  CROP  P06 P06_c01.jpg scan_box=441,1216,1151,1317 size=700x100
2026-12-03 20:09:38 UTC  CROP  P06 P06_c02.jpg scan_box=443,1309,921,1395 size=700x126
2026-12-03 20:09:38 UTC  CROP  P06 P06_c03.jpg scan_box=453,1390,1145,1601 size=700x213
2026-12-03 20:09:38 UTC  CROP  P09 P09_c01.jpg scan_box=255,1821,556,1925 size=700x242
2026-12-03 20:09:39 UTC  CROP  P10 P10_c01.jpg scan_box=522,2043,904,2143 size=700x183
2026-12-03 20:09:39 UTC  CROP  P11 P11_c01.jpg scan_box=245,2128,676,2231 size=700x167
2026-12-03 20:09:39 UTC  CROP  P12 P12_c01.jpg scan_box=1084,1982,1677,2092 size=700x130
2026-12-03 20:09:39 UTC  CROP  P14 P14_c01.jpg scan_box=1304,1170,1640,1550 size=619x700 on=G03
2026-12-03 20:09:39 UTC  CROP  P04 P04_c01.jpg scan_box=833,856,1190,946 size=700x176
2026-12-03 20:09:58 UTC  READINGS  places=8 letters=8 seen_sha256=e76379b58d7432de73f0b8d102c68a95eb27bb2da75b2922c003e958cca7d02e
2026-12-03 20:10:08 UTC  CROP  X01 X01_c01.jpg scan_box=688,2209,897,2267 size=700x194 on=G05
2026-12-03 20:10:14 UTC  CROP  P13 P13_c01.jpg scan_box=426,2180,1048,2334 size=700x173 on=G05
2026-12-03 20:10:46 UTC  APPLY  places=8 changed=9 page_sha256=6b40d3e3682632c0d4d4c81149022871ef7d530370a0db8f1210c80bccd21a76 answers_sha256=414ffab0bdd14bb86881c092e86b9ea480c89f2fb8000f2a37dc403f083abf5a unknown_commands=0
2026-12-03 20:10:46 UTC  DONE  all conditions hold
2026-12-03 20:15:22 UTC  DONE  all conditions hold
```

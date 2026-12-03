# How the run worked: Q46_09_46_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_09_46_008

Page: cote 46, scan 8. Written by tools/done.py from out/progress.log, 2026-12-03 15:15:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:09:31 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=20
2026-12-03 15:10:32 UTC  CROP  P02 P02_c01.jpg scan_box=1215,118,1543,206 size=700x188
2026-12-03 15:10:32 UTC  CROP  P03 P03_c01.jpg scan_box=580,261,691,333 size=700x454
2026-12-03 15:10:32 UTC  CROP  P06 P06_c01.jpg scan_box=635,435,1119,561 size=700x182
2026-12-03 15:10:33 UTC  CROP  P08 P08_c01.jpg scan_box=1216,624,1399,739 size=700x440
2026-12-03 15:10:33 UTC  CROP  P09 P09_c01.jpg scan_box=1283,680,1662,762 size=700x151
2026-12-03 15:10:33 UTC  CROP  P11 P11_c01.jpg scan_box=822,1006,910,1053 size=700x374
2026-12-03 15:10:33 UTC  CROP  P14 P14_c01.jpg scan_box=256,1898,423,1968 size=700x293
2026-12-03 15:10:33 UTC  CROP  P15 P15_c01.jpg scan_box=1151,1820,1419,1898 size=700x204
2026-12-03 15:10:34 UTC  CROP  P17 P17_c01.jpg scan_box=1406,1912,1702,2016 size=700x246
2026-12-03 15:10:34 UTC  CROP  P18 P18_c01.jpg scan_box=258,2085,362,2152 size=700x451
2026-12-03 15:10:34 UTC  CROP  P05 P05_c01.jpg scan_box=1277,230,1515,328 size=700x288 on=G01
2026-12-03 15:11:56 UTC  READINGS  places=10 letters=20 seen_sha256=a21d3fde3bed90564085c363693a5d94f38c1ecbf66c892358e4ff785740e153
2026-12-03 15:13:27 UTC  CROP  X01 X01_c01.jpg scan_box=375,370,602,445 size=700x231 on=G01
2026-12-03 15:14:17 UTC  APPLY  places=10 changed=5 page_sha256=8b5cf931212ef573cf70a4abb8660f0fb59b6d2e8207c61d9c07e8b2444de48e answers_sha256=4e34f49b11b24256906fcf83a2c24d6d34b63ce23ecd844f1d6603c5f4fa924b unknown_commands=1
2026-12-03 15:14:17 UTC  DONE  all conditions hold
2026-12-03 15:15:05 UTC  DONE  all conditions hold
```

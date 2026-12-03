# How the run worked: Q156x7_05_156-7_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_05_156-7_034

Page: cote 156-7, scan 34. Written by tools/done.py from out/progress.log, 2026-12-03 12:14:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:06:34 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=17
2026-12-03 12:08:06 UTC  CROP  P01 P01_c01.jpg scan_box=236,144,758,225 size=700x109
2026-12-03 12:08:06 UTC  CROP  P02 P02_c01.jpg scan_box=573,256,703,331 size=700x404
2026-12-03 12:08:06 UTC  CROP  P02 P02_c02.jpg scan_box=367,263,761,540 size=700x492
2026-12-03 12:08:07 UTC  CROP  P03 P03_c01.jpg scan_box=293,677,591,789 size=700x263
2026-12-03 12:08:07 UTC  CROP  P04 P04_c01.jpg scan_box=847,678,1226,762 size=700x155
2026-12-03 12:08:07 UTC  CROP  P05 P05_c01.jpg scan_box=573,813,654,871 size=700x501
2026-12-03 12:08:07 UTC  CROP  P06 P06_c01.jpg scan_box=1085,761,1195,832 size=700x452
2026-12-03 12:08:07 UTC  CROP  P07 P07_c01.jpg scan_box=1091,929,1275,999 size=700x266
2026-12-03 12:08:07 UTC  CROP  P08 P08_c01.jpg scan_box=611,1341,920,1442 size=700x229
2026-12-03 12:08:08 UTC  CROP  P09 P09_c01.jpg scan_box=881,1442,980,1496 size=700x382
2026-12-03 12:08:08 UTC  CROP  P10 P10_c01.jpg scan_box=332,1540,586,1640 size=700x276
2026-12-03 12:08:08 UTC  CROP  P11 P11_c01.jpg scan_box=1283,1624,1551,1739 size=700x300
2026-12-03 12:08:08 UTC  CROP  P11 P11_c02.jpg scan_box=335,1798,844,1899 size=700x139
2026-12-03 12:08:08 UTC  CROP  P12 P12_c01.jpg scan_box=1072,1758,1213,1834 size=700x377
2026-12-03 12:08:08 UTC  CROP  P13 P13_c01.jpg scan_box=683,1822,936,1934 size=700x310
2026-12-03 12:08:08 UTC  CROP  P15 P15_c01.jpg scan_box=880,2032,1029,2110 size=700x366
2026-12-03 12:08:09 UTC  CROP  P16 P16_c01.jpg scan_box=1081,2010,1429,2090 size=700x161
2026-12-03 12:08:09 UTC  CROP  P17 P17_c01.jpg scan_box=366,2127,573,2221 size=700x318
2026-12-03 12:09:49 UTC  READINGS  places=16 letters=27 seen_sha256=89fcb9fa04299ab644cf8e54e6e8bd234089c3fb2204183a1573c588d398eb1a
2026-12-03 12:10:20 UTC  CROP  P02 P02_c03.jpg scan_box=1108,257,1298,316 size=700x217
2026-12-03 12:14:10 UTC  APPLY  places=16 changed=13 page_sha256=e8a982317276c0e60d3860ffa5a653cbdf27e3444a21c8562f77846f0e53f788 answers_sha256=73600ac58cff7ec2cdb46ac9e35b5bcef8a8981882bf3e756b11944b2b740a4f unknown_commands=0
2026-12-03 12:14:10 UTC  DONE  all conditions hold
2026-12-03 12:14:39 UTC  DONE  all conditions hold
```

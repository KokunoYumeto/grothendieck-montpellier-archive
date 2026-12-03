# How the run worked: Q157x5_44_157-5_222

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_44_157-5_222

Page: cote 157-5, scan 222. Written by tools/done.py from out/progress.log, 2026-12-03 15:34:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:26:05 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=24
2026-12-03 15:27:06 UTC  CROP  P01 P01_c01.jpg scan_box=195,99,487,170 size=700x170
2026-12-03 15:27:06 UTC  CROP  P02 P02_c01.jpg scan_box=815,76,973,163 size=700x385
2026-12-03 15:27:06 UTC  CROP  P04 P04_c01.jpg scan_box=700,164,997,269 size=700x247
2026-12-03 15:27:06 UTC  CROP  P05 P05_c01.jpg scan_box=208,363,339,449 size=700x460
2026-12-03 15:27:07 UTC  CROP  P07 P07_c01.jpg scan_box=1122,308,1520,405 size=700x171
2026-12-03 15:27:07 UTC  CROP  P08 P08_c01.jpg scan_box=1231,482,1411,588 size=700x412
2026-12-03 15:27:07 UTC  CROP  P14 P14_c01.jpg scan_box=676,948,883,1038 size=700x304 on=G03
2026-12-03 15:27:07 UTC  CROP  P16 P16_c01.jpg scan_box=854,1325,1376,1437 size=700x150
2026-12-03 15:27:08 UTC  CROP  P17 P17_c01.jpg scan_box=187,1583,519,1719 size=700x287
2026-12-03 15:27:08 UTC  CROP  P18 P18_c01.jpg scan_box=808,1561,1106,1672 size=700x261
2026-12-03 15:27:08 UTC  CROP  P20 P20_c01.jpg scan_box=1269,1665,1634,1849 size=700x353
2026-12-03 15:27:09 UTC  CROP  P21 P21_c01.jpg scan_box=664,1809,814,1906 size=700x453
2026-12-03 15:28:51 UTC  CROP  P17 P17_c02.jpg scan_box=938,1440,1415,1568 size=700x188
2026-12-03 15:28:52 UTC  CROP  P20 P20_c02.jpg scan_box=518,1748,1263,1887 size=700x131
2026-12-03 15:29:44 UTC  READINGS  places=12 letters=12 seen_sha256=38bfd79d170b26593d81258a3b6acb1ec316cfcf494bd662e6a46d9438dc7f93
2026-12-03 15:31:50 UTC  CROP  X01 X01_c01.jpg scan_box=615,1394,783,1539 size=700x604 on=G03
2026-12-03 15:31:50 UTC  CROP  X02 X02_c01.jpg scan_box=1149,1973,1317,2064 size=700x379 on=G03
2026-12-03 15:34:20 UTC  APPLY  places=12 changed=14 page_sha256=5836daec59a4620c2f0054633026633a87ac3e133ebea8e676670c782a5c0030 answers_sha256=d0445cf28b18225a8d8e4efe9f7e556bd8e30f46b8a92989720cb2c30a82cb28 unknown_commands=0
2026-12-03 15:34:20 UTC  DONE  all conditions hold
```

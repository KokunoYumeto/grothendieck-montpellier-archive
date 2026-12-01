# How the run worked: WT34A_34_117

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run WT34A_34_117

Page: cote 34, scan 117. Written by tools/done.py from out/progress.log, 2026-12-01 14:38:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 14:23:11 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=6
2026-12-01 14:23:35 UTC  CROP  P01 P01_c01.jpg scan_box=598,113,692,175 size=700x462
2026-12-01 14:23:37 UTC  CROP  P02 P02_c01.jpg scan_box=1305,128,1468,198 size=700x301
2026-12-01 14:23:37 UTC  CROP  P02 P02_c02.jpg scan_box=1472,123,1620,183 size=700x284
2026-12-01 14:23:37 UTC  CROP  P04 P04_c01.jpg scan_box=1078,235,1158,294 size=700x516
2026-12-01 14:23:37 UTC  CROP  P08 P08_c01.jpg scan_box=615,795,912,870 size=700x177
2026-12-01 14:23:38 UTC  CROP  P08 P08_c02.jpg scan_box=906,791,1162,882 size=700x249
2026-12-01 14:23:40 UTC  CROP  P09 P09_c01.jpg scan_box=297,920,352,969 size=700x624
2026-12-01 14:23:40 UTC  CROP  P17 P17_c01.jpg scan_box=331,1523,576,1605 size=700x234
2026-12-01 14:23:41 UTC  CROP  P17 P17_c02.jpg scan_box=770,1529,915,1618 size=700x430
2026-12-01 14:23:41 UTC  CROP  P17 P17_c03.jpg scan_box=310,1427,822,1502 size=700x103
2026-12-01 14:23:41 UTC  CROP  P17 P17_c04.jpg scan_box=309,1647,912,1750 size=700x120
2026-12-01 14:24:24 UTC  CROP  P04 P04_c02.jpg scan_box=240,70,298,136 size=615x700 on=G01
2026-12-01 14:24:25 UTC  CROP  P04 P04_c03.jpg scan_box=933,230,1031,289 size=700x421 on=G01
2026-12-01 14:24:27 UTC  CROP  P08 P08_c03.jpg scan_box=1551,803,1661,857 size=700x344 on=G02
2026-12-01 14:24:27 UTC  CROP  P17 P17_c05.jpg scan_box=972,1500,1160,1580 size=700x298 on=G03
2026-12-01 14:24:27 UTC  CROP  P17 P17_c06.jpg scan_box=661,713,814,776 size=700x288 on=G02
2026-12-01 14:24:43 UTC  READINGS  places=6 letters=11 seen_sha256=75813995f051f019683373ff5a0e93f91e11aea68338c366f081f6740d6ea915
2026-12-01 14:24:57 UTC  CROP  P08 P08_c04.jpg scan_box=708,116,893,176 size=700x227 on=G01
2026-12-01 14:24:58 UTC  CROP  P17 P17_c07.jpg scan_box=362,1652,766,1734 size=700x142 on=G03
2026-12-01 14:25:42 UTC  APPLY  places=6 changed=4 page_sha256=bae2ea9f67f1f80e172787a65bac8c46fd8ffde0c16f0893f7568b7bc92b4dd2 answers_sha256=f0089f293c6d19e6e0ed5965ff57bc3bb7e87a5b50851f20e7308ad6b8409793 unknown_commands=0
2026-12-01 14:25:43 UTC  DONE  all conditions hold
2026-12-01 14:36:28 UTC  DONE  all conditions hold
2026-12-01 14:38:42 UTC  DONE  all conditions hold
```

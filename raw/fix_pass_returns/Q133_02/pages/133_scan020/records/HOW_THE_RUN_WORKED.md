# How the run worked: Q133_02_133_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q133_02_133_020

Page: cote 133, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 13:28:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:08:56 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=27
2026-12-02 13:11:03 UTC  CROP  P02 P02_c01.jpg scan_box=579,121,675,185 size=700x467
2026-12-02 13:11:03 UTC  CROP  P04 P04_c01.jpg scan_box=219,191,477,256 size=700x176
2026-12-02 13:11:04 UTC  CROP  P05 P05_c01.jpg scan_box=215,183,771,320 size=700x172
2026-12-02 13:11:04 UTC  CROP  P05 P05_c02.jpg scan_box=1215,241,1449,312 size=700x212
2026-12-02 13:11:04 UTC  CROP  P08 P08_c01.jpg scan_box=219,310,888,426 size=700x121
2026-12-02 13:11:04 UTC  CROP  P10 P10_c01.jpg scan_box=1289,429,1667,553 size=700x230
2026-12-02 13:11:04 UTC  CROP  P10 P10_c02.jpg scan_box=258,556,403,624 size=700x328 on=G02
2026-12-02 13:11:05 UTC  CROP  P11 P11_c01.jpg scan_box=739,616,1447,745 size=700x128
2026-12-02 13:11:05 UTC  CROP  P12 P12_c01.jpg scan_box=660,749,802,814 size=700x320
2026-12-02 13:11:05 UTC  CROP  P13 P13_c01.jpg scan_box=1223,747,1349,820 size=700x406
2026-12-02 13:11:05 UTC  CROP  P16 P16_c01.jpg scan_box=285,1053,395,1122 size=700x439
2026-12-02 13:11:05 UTC  CROP  P17 P17_c01.jpg scan_box=416,1034,1035,1147 size=700x128
2026-12-02 13:11:06 UTC  CROP  P20 P20_c01.jpg scan_box=1082,1476,1203,1565 size=700x515
2026-12-02 13:11:06 UTC  CROP  P21 P21_c01.jpg scan_box=361,1583,853,1714 size=700x186
2026-12-02 13:11:06 UTC  CROP  P21 P21_c02.jpg scan_box=1193,1620,1657,1726 size=700x160
2026-12-02 13:11:06 UTC  CROP  P23 P23_c01.jpg scan_box=493,1835,1159,1970 size=700x142
2026-12-02 13:11:06 UTC  CROP  P23 P23_c02.jpg scan_box=1208,1786,1652,1959 size=700x273
2026-12-02 13:11:06 UTC  CROP  P25 P25_c01.jpg scan_box=722,1977,1141,2063 size=700x144
2026-12-02 13:11:07 UTC  CROP  P26 P26_c01.jpg scan_box=1081,2077,1440,2169 size=700x179
2026-12-02 13:11:07 UTC  CROP  P27 P27_c01.jpg scan_box=995,2199,1416,2332 size=700x221
2026-12-02 13:12:05 UTC  CROP  X01 X01_c01.jpg scan_box=991,345,1685,489 size=700x145 on=G01
2026-12-02 13:12:06 UTC  CROP  P19 P19_c01.jpg scan_box=1327,1040,1687,1336 size=700x576 on=page.jpg
2026-12-02 13:13:22 UTC  READINGS  places=18 letters=36 seen_sha256=51250b4b05fcca7e66c4b0d4268b11f881eb9ec4a99d3fb9ff95cb5ed139896e
2026-12-02 13:16:17 UTC  APPLY  places=18 changed=8 page_sha256=9add0a3921f490b10916656048c40765688d95967a7a74c4caa89e0372094782 answers_sha256=f78fad4cc49fb90104a3f424416397c23defe39e7285f504f3457a728e6bc081 unknown_commands=0
2026-12-02 13:16:17 UTC  DONE  all conditions hold
2026-12-02 13:26:41 UTC  APPLY  places=18 changed=8 page_sha256=9add0a3921f490b10916656048c40765688d95967a7a74c4caa89e0372094782 answers_sha256=70e2e8b535ebd42749b969b05effe72a1a10054f60b4359c1afd9d9de0988b06 unknown_commands=0
2026-12-02 13:26:41 UTC  DONE  all conditions hold
2026-12-02 13:28:06 UTC  DONE  all conditions hold
```

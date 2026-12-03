# How the run worked: Q157x2_80_157-2_400

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_80_157-2_400

Page: cote 157-2, scan 400. Written by tools/done.py from out/progress.log, 2026-12-03 17:15:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:07:40 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=24
2026-12-03 17:08:26 UTC  CROP  P07 P07_c01.jpg scan_box=980,714,1170,814 size=700x368
2026-12-03 17:08:26 UTC  CROP  P10 P10_c01.jpg scan_box=1490,1129,1591,1209 size=700x554
2026-12-03 17:08:27 UTC  CROP  P14 P14_c01.jpg scan_box=502,1445,883,1549 size=700x191
2026-12-03 17:08:27 UTC  CROP  P19 P19_c01.jpg scan_box=290,1716,637,1859 size=700x288 on=G04
2026-12-03 17:08:28 UTC  CROP  P20 P20_c01.jpg scan_box=1286,2051,1581,2155 size=700x247
2026-12-03 17:08:28 UTC  CROP  P21 P21_c01.jpg scan_box=459,2220,674,2301 size=700x264
2026-12-03 17:08:29 UTC  CROP  P22 P22_c01.jpg scan_box=1226,2152,1328,2267 size=621x700
2026-12-03 17:08:29 UTC  CROP  P23 P23_c01.jpg scan_box=326,2285,589,2354 size=700x184
2026-12-03 17:08:30 UTC  CROP  P24 P24_c01.jpg scan_box=1188,2238,1363,2333 size=700x380
2026-12-03 17:08:30 UTC  CROP  P25 P25_c01.jpg scan_box=142,1716,318,2090 size=329x700 on=G04
2026-12-03 17:10:06 UTC  CROP  P20 P20_c02.jpg scan_box=1418,2047,1584,2151 size=700x439
2026-12-03 17:10:06 UTC  CROP  P25 P25_c02.jpg scan_box=80,1673,376,2100 size=485x700 on=G04
2026-12-03 17:11:11 UTC  READINGS  places=10 letters=10 seen_sha256=0bb0144226f68360c73a8bf8a3679827b0a489d1d9729f2ab8ffc3dbad8550b4
2026-12-03 17:13:42 UTC  CROP  P05 P05_c01.jpg scan_box=242,531,876,757 size=700x250 on=G01
2026-12-03 17:15:35 UTC  APPLY  places=10 changed=6 page_sha256=cb4311fb723bd80f55f61cfc8d131d54eb77d8ff78f61dceeb7db96673e8235c answers_sha256=3853fe71277f50eaba3009d820ead82108a8bb164aa972a47a57cff84b53b889 unknown_commands=0
2026-12-03 17:15:35 UTC  DONE  all conditions hold
```

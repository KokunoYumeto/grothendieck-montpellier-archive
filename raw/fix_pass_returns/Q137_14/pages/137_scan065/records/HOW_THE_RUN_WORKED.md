# How the run worked: Q137_14_137_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_14_137_065

Page: cote 137, scan 65. Written by tools/done.py from out/progress.log, 2026-12-03 14:19:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 12 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 6 |
| SKELETON | 2 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:11:13 UTC  PLACES  places=27 pictures=6 his=0 placed_by_map=31
2026-12-03 14:12:53 UTC  CROP  P01 P01_c01.jpg scan_box=240,55,602,144 size=700x172 on=page.jpg
2026-12-03 14:12:54 UTC  CROP  P04 P04_c01.jpg scan_box=288,431,341,511 size=464x700
2026-12-03 14:12:54 UTC  CROP  P05 P05_c01.jpg scan_box=735,407,960,483 size=700x236
2026-12-03 14:12:54 UTC  CROP  P05 P05_c02.jpg scan_box=956,398,1197,489 size=700x264
2026-12-03 14:12:54 UTC  CROP  P06 P06_c01.jpg scan_box=444,491,906,582 size=700x138
2026-12-03 14:12:54 UTC  CROP  P07 P07_c01.jpg scan_box=971,501,1254,570 size=700x171
2026-12-03 14:12:54 UTC  CROP  P08 P08_c01.jpg scan_box=285,603,364,689 size=643x700
2026-12-03 14:12:54 UTC  CROP  P09 P09_c01.jpg scan_box=1028,596,1097,685 size=543x700
2026-12-03 14:12:55 UTC  CROP  P10 P10_c01.jpg scan_box=1177,587,1239,675 size=493x700
2026-12-03 14:12:55 UTC  CROP  P12 P12_c01.jpg scan_box=536,766,822,854 size=700x215
2026-12-03 14:12:55 UTC  CROP  P12 P12_c02.jpg scan_box=864,766,1174,856 size=700x203
2026-12-03 14:12:55 UTC  CROP  P14 P14_c01.jpg scan_box=457,954,983,1055 size=700x134 on=G04
2026-12-03 14:12:55 UTC  CROP  P15 P15_c01.jpg scan_box=559,1121,1390,1209 size=700x74
2026-12-03 14:12:55 UTC  CROP  P18 P18_c01.jpg scan_box=831,1212,1236,1293 size=700x140
2026-12-03 14:12:56 UTC  CROP  P19 P19_c01.jpg scan_box=1255,1199,1411,1288 size=700x399
2026-12-03 14:12:56 UTC  CROP  P20 P20_c01.jpg scan_box=575,1365,941,1543 size=700x340
2026-12-03 14:12:56 UTC  CROP  P21 P21_c01.jpg scan_box=590,1545,1056,1638 size=700x140
2026-12-03 14:12:56 UTC  CROP  P22 P22_c01.jpg scan_box=1324,1625,1498,1737 size=700x451
2026-12-03 14:12:56 UTC  CROP  P23 P23_c01.jpg scan_box=460,1863,548,1927 size=700x509
2026-12-03 14:12:56 UTC  CROP  P24 P24_c01.jpg scan_box=1071,1939,1386,2004 size=700x144
2026-12-03 14:12:57 UTC  CROP  P25 P25_c01.jpg scan_box=582,2006,677,2069 size=700x464
2026-12-03 14:12:57 UTC  CROP  P26 P26_c01.jpg scan_box=826,2001,1017,2065 size=700x235
2026-12-03 14:12:57 UTC  CROP  P27 P27_c01.jpg scan_box=1169,2070,1266,2138 size=700x491
2026-12-03 14:12:57 UTC  CROP  P28 P28_c01.jpg scan_box=1333,2063,1415,2151 size=652x700
2026-12-03 14:12:57 UTC  CROP  P29 P29_c01.jpg scan_box=366,2128,517,2198 size=700x325
2026-12-03 14:12:57 UTC  CROP  P30 P30_c01.jpg scan_box=653,2139,765,2203 size=700x400
2026-12-03 14:12:58 UTC  CROP  P31 P31_c01.jpg scan_box=1160,2142,1364,2205 size=700x216
2026-12-03 14:12:58 UTC  CROP  P32 P32_c01.jpg scan_box=30,968,288,1342 size=483x700 on=G04
2026-12-03 14:12:58 UTC  CROP  P33 P33_c01.jpg scan_box=33,2143,129,2217 size=700x540 on=page.jpg
2026-12-03 14:14:47 UTC  READINGS  places=27 letters=43 seen_sha256=15046919e387dbfd67691d7b9cf3f60d55e5d73dc6d821c4ba0638e31d83d9b9
2026-12-03 14:16:09 UTC  CROP  P06 P06_c02.jpg scan_box=447,489,507,575 size=488x700
2026-12-03 14:16:09 UTC  CROP  P20 P20_c02.jpg scan_box=1340,1379,1418,1450 size=700x637
2026-12-03 14:16:09 UTC  CROP  P29 P29_c02.jpg scan_box=455,2132,509,2190 size=652x700
2026-12-03 14:19:18 UTC  APPLY  places=27 changed=20 page_sha256=cba1314a20044c9db1b78e8f4d7ca2c7b41d9942b315a47fd2732b2f2b8e7b23 answers_sha256=f26dcbf0cdd7c43994ba2d8abde05b9858f98618d311b9da4a9a892f7ce2ae3b unknown_commands=0
2026-12-03 14:19:18 UTC  DONE  all conditions hold
```

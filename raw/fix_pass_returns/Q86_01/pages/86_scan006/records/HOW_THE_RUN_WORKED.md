# How the run worked: Q86_01_86_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q86_01_86_006

Page: cote 86, scan 6. Written by tools/done.py from out/progress.log, 2026-12-03 08:49:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 14 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:44:27 UTC  PLACES  places=17 pictures=7 his=0 placed_by_map=20
2026-12-03 08:45:40 UTC  CROP  P01 P01_c01.jpg scan_box=199,43,490,139 size=700x231
2026-12-03 08:45:40 UTC  CROP  P03 P03_c01.jpg scan_box=604,209,851,321 size=700x317
2026-12-03 08:45:40 UTC  CROP  P04 P04_c01.jpg scan_box=223,344,320,421 size=700x556
2026-12-03 08:45:41 UTC  CROP  P05 P05_c01.jpg scan_box=753,338,1315,532 size=700x242
2026-12-03 08:45:41 UTC  CROP  P05 P05_c02.jpg scan_box=1323,392,1602,560 size=700x422
2026-12-03 08:45:41 UTC  CROP  P07 P07_c01.jpg scan_box=619,766,1111,876 size=700x157 on=G03
2026-12-03 08:45:41 UTC  CROP  P07 P07_c02.jpg scan_box=1082,745,1644,875 size=700x162 on=G03
2026-12-03 08:45:41 UTC  CROP  P08 P08_c01.jpg scan_box=935,819,1294,918 size=700x193 on=G03
2026-12-03 08:45:41 UTC  CROP  P09 P09_c01.jpg scan_box=999,838,1529,938 size=700x132
2026-12-03 08:45:41 UTC  CROP  P10 P10_c01.jpg scan_box=1338,878,1646,972 size=700x214
2026-12-03 08:45:42 UTC  CROP  P11 P11_c01.jpg scan_box=539,981,1082,1048 size=700x86
2026-12-03 08:45:42 UTC  CROP  P15 P15_c01.jpg scan_box=716,1348,1186,1438 size=700x134
2026-12-03 08:45:42 UTC  CROP  P18 P18_c01.jpg scan_box=406,1841,557,1924 size=700x385
2026-12-03 08:45:42 UTC  CROP  P19 P19_c01.jpg scan_box=1034,2016,1661,2228 size=700x237 on=page.jpg
2026-12-03 08:45:42 UTC  CROP  P20 P20_c01.jpg scan_box=1106,2210,1445,2301 size=700x188
2026-12-03 08:45:42 UTC  CROP  P21 P21_c01.jpg scan_box=21,616,380,815 size=700x388 on=G03
2026-12-03 08:45:43 UTC  CROP  P22 P22_c01.jpg scan_box=10,1022,328,1362 size=655x700
2026-12-03 08:45:43 UTC  CROP  X01 X01_c01.jpg scan_box=900,1423,1080,1485 size=700x241 on=G04
2026-12-03 08:45:43 UTC  CROP  X02 X02_c01.jpg scan_box=833,1512,1035,1572 size=700x208 on=G05
2026-12-03 08:46:36 UTC  CROP  P19 P19_c02.jpg scan_box=1213,2088,1653,2180 size=700x146 on=page.jpg
2026-12-03 08:46:36 UTC  CROP  P09 P09_c02.jpg scan_box=1026,839,1338,924 size=700x191 on=G03
2026-12-03 08:47:27 UTC  READINGS  places=17 letters=34 seen_sha256=fdb69e21fb5e5c79a531dedce1feb96f957b648b1c9ad700b14c9655b8acecf7
2026-12-03 08:49:46 UTC  APPLY  places=17 changed=3 page_sha256=ff14a7b2ad89e86add2188db7b21bc4c4e434f86880edd99cba2dd895d7b7354 answers_sha256=3f2fefe852463f7c98dc8698fc6842ee6ca4f6c0178f5839be54bd4718088359 unknown_commands=0
2026-12-03 08:49:46 UTC  DONE  all conditions hold
```

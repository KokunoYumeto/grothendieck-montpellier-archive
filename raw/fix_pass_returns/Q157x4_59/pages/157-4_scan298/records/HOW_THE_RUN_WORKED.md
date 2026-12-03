# How the run worked: Q157x4_59_157-4_298

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_59_157-4_298

Page: cote 157-4, scan 298. Written by tools/done.py from out/progress.log, 2026-12-03 19:19:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:11:53 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=19
2026-12-03 19:12:56 UTC  CROP  P02 P02_c01.jpg scan_box=687,173,839,319 size=700x672 on=G01
2026-12-03 19:12:56 UTC  CROP  P06 P06_c01.jpg scan_box=637,771,1159,903 size=700x177 on=G02
2026-12-03 19:12:56 UTC  CROP  P06 P06_c02.jpg scan_box=1008,830,1647,982 size=700x167 on=G02
2026-12-03 19:12:57 UTC  CROP  P07 P07_c01.jpg scan_box=248,1053,389,1142 size=700x442 on=G02
2026-12-03 19:12:57 UTC  CROP  P09 P09_c01.jpg scan_box=1217,1061,1567,1174 size=700x226 on=G03
2026-12-03 19:12:57 UTC  CROP  P14 P14_c01.jpg scan_box=1433,1461,1663,1552 size=700x277 on=G04
2026-12-03 19:12:57 UTC  CROP  P19 P19_c01.jpg scan_box=476,2215,1294,2342 size=700x109 on=G04
2026-12-03 19:12:57 UTC  CROP  P20 P20_c01.jpg scan_box=1197,771,1654,885 size=700x175 on=M01
2026-12-03 19:14:08 UTC  CROP  P06 P06_c03.jpg scan_box=23,916,726,1228 size=700x311 on=page.jpg
2026-12-03 19:14:37 UTC  READINGS  places=7 letters=7 seen_sha256=25ffb58545a1bf23a05cad0e0a37c4b75a4c8e73c8b1150bfb0e88439d27cafe
2026-12-03 19:17:08 UTC  CROP  X01 X01_c01.jpg scan_box=688,2091,799,2164 size=700x460 on=G04
2026-12-03 19:18:33 UTC  APPLY  places=7 changed=8 page_sha256=7810ea9ff382e01af6d836ac79f829382a52838e1c105ec4dbe35b1d62e3af6c answers_sha256=ac29cfb5dedb1e96f3107aff291174af26c101d863dcc1077f472a8d8957d231 unknown_commands=0
2026-12-03 19:18:33 UTC  DONE  all conditions hold
2026-12-03 19:19:10 UTC  DONE  all conditions hold
```

# How the run worked: Q57_17_57_218

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_17_57_218

Page: cote 57, scan 218. Written by tools/done.py from out/progress.log, 2026-12-03 15:22:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:12:16 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=14
2026-12-03 15:13:03 UTC  CROP  P01 P01_c01.jpg scan_box=1206,455,1650,559 size=700x164
2026-12-03 15:13:04 UTC  CROP  P02 P02_c01.jpg scan_box=666,1131,1603,1235 size=700x78
2026-12-03 15:13:04 UTC  CROP  P03 P03_c01.jpg scan_box=1010,1243,1196,1300 size=700x215
2026-12-03 15:13:04 UTC  CROP  P04 P04_c01.jpg scan_box=1229,1238,1319,1336 size=643x700
2026-12-03 15:13:05 UTC  CROP  P05 P05_c01.jpg scan_box=380,1528,652,1618 size=700x232
2026-12-03 15:13:05 UTC  CROP  P07 P07_c01.jpg scan_box=798,1752,973,1896 size=700x576
2026-12-03 15:13:05 UTC  CROP  P09 P09_c01.jpg scan_box=1228,1763,1616,1866 size=700x186
2026-12-03 15:13:05 UTC  CROP  P10 P10_c01.jpg scan_box=1530,1792,1674,1874 size=700x399
2026-12-03 15:13:06 UTC  CROP  P11 P11_c01.jpg scan_box=932,1885,1226,1978 size=700x221
2026-12-03 15:13:06 UTC  CROP  P13 P13_c01.jpg scan_box=1483,1955,1716,2035 size=700x240
2026-12-03 15:13:06 UTC  CROP  P14 P14_c01.jpg scan_box=1049,2161,1130,2211 size=700x432
2026-12-03 15:13:51 UTC  READINGS  places=12 letters=24 seen_sha256=27d3082cf5b7a26c27c0be543e60afab9a424ec0d249eb5635529237056bec7c
2026-12-03 15:15:28 UTC  CROP  P01 P01_c02.jpg scan_box=1192,245,1497,339 size=700x216
2026-12-03 15:15:28 UTC  CROP  P01 P01_c03.jpg scan_box=732,991,1017,1084 size=700x228
2026-12-03 15:16:48 UTC  APPLY  places=12 changed=6 page_sha256=ca8cfab60e04e1f7dd1a0129b26c9572b5bfa7b028b6f185c28d72ca8f3d21d2 answers_sha256=da34db0f7114e2a2f42e9228706d0b481bfc0793360ed43f5c0ea5f6de7131b6 unknown_commands=0
2026-12-03 15:16:48 UTC  DONE  all conditions hold
2026-12-03 15:22:28 UTC  DONE  all conditions hold
```

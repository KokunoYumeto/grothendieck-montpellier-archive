# How the run worked: Q157x5_87_157-5_438

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_87_157-5_438

Page: cote 157-5, scan 438. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:37:43 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=23
2026-12-03 15:38:52 UTC  CROP  P01 P01_c01.jpg scan_box=795,124,1053,223 size=700x269
2026-12-03 15:38:52 UTC  CROP  P02 P02_c01.jpg scan_box=517,289,1088,421 size=700x162
2026-12-03 15:38:53 UTC  CROP  P04 P04_c01.jpg scan_box=921,487,1017,569 size=700x598
2026-12-03 15:38:53 UTC  CROP  P06 P06_c01.jpg scan_box=701,577,905,679 size=700x350
2026-12-03 15:38:53 UTC  CROP  P08 P08_c01.jpg scan_box=478,688,594,765 size=700x465
2026-12-03 15:38:53 UTC  CROP  P10 P10_c01.jpg scan_box=200,802,564,992 size=700x365
2026-12-03 15:38:54 UTC  CROP  P11 P11_c01.jpg scan_box=723,923,990,1033 size=700x288
2026-12-03 15:38:54 UTC  CROP  P12 P12_c01.jpg scan_box=671,1046,763,1145 size=651x700
2026-12-03 15:38:54 UTC  CROP  P14 P14_c01.jpg scan_box=554,1236,957,1339 size=700x179
2026-12-03 15:38:55 UTC  CROP  P18 P18_c01.jpg scan_box=1246,1376,1372,1487 size=700x617
2026-12-03 15:38:55 UTC  CROP  P19 P19_c01.jpg scan_box=1418,1583,1660,1699 size=700x336
2026-12-03 15:38:56 UTC  CROP  P20 P20_c01.jpg scan_box=1430,1814,1659,1901 size=700x266 on=G03
2026-12-03 15:38:56 UTC  CROP  P22 P22_c01.jpg scan_box=1019,1895,1210,1970 size=700x275
2026-12-03 15:38:56 UTC  CROP  P23 P23_c01.jpg scan_box=247,2201,517,2309 size=700x280
2026-12-03 15:40:36 UTC  READINGS  places=14 letters=14 seen_sha256=65884b029ae3e94751bd6f454619d8271349bcdb3d33c58a946a51cbba7143c9
2026-12-03 15:41:50 UTC  CROP  X01 X01_c01.jpg scan_box=407,1870,556,1979 size=700x512 on=G03
2026-12-03 15:43:23 UTC  APPLY  places=14 changed=12 page_sha256=d051469571cf11f527ee555c8168f51df768b3011dfd89f69c7e68cbfca01969 answers_sha256=a2359134512c52a49f2821df2273d9a2ec17778c837a2fd0c2f1052a178123e0 unknown_commands=0
2026-12-03 15:43:23 UTC  DONE  all conditions hold
2026-12-03 16:02:26 UTC  DONE  all conditions hold
```

# How the run worked: P84_05_84_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_05_84_027

Page: cote 84, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 08:15:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 8 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:08:33 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=19
2026-12-02 08:09:34 UTC  CROP  P01 P01_c01.jpg scan_box=521,58,699,178 size=700x472
2026-12-02 08:09:34 UTC  CROP  P02 P02_c01.jpg scan_box=339,195,404,267 size=632x700
2026-12-02 08:09:34 UTC  CROP  P03 P03_c01.jpg scan_box=1319,264,1540,328 size=700x203
2026-12-02 08:09:34 UTC  CROP  P04 P04_c01.jpg scan_box=355,373,422,455 size=572x700
2026-12-02 08:09:35 UTC  CROP  P08 P08_c01.jpg scan_box=730,693,826,783 size=700x656
2026-12-02 08:09:35 UTC  CROP  P09 P09_c01.jpg scan_box=1330,824,1399,924 size=483x700
2026-12-02 08:09:35 UTC  CROP  P10 P10_c01.jpg scan_box=379,1094,742,1229 size=700x260
2026-12-02 08:09:35 UTC  CROP  P14 P14_c01.jpg scan_box=735,1703,869,1776 size=700x381
2026-12-02 08:09:35 UTC  CROP  P16 P16_c01.jpg scan_box=882,2070,1173,2155 size=700x204
2026-12-02 08:09:35 UTC  CROP  P17 P17_c01.jpg scan_box=688,2173,836,2265 size=700x435
2026-12-02 08:09:36 UTC  CROP  P18 P18_c01.jpg scan_box=885,2259,940,2312 size=700x675
2026-12-02 08:09:36 UTC  CROP  P18 P18_c02.jpg scan_box=751,1010,816,1069 size=700x635 on=G02
2026-12-02 08:09:36 UTC  CROP  P18 P18_c03.jpg scan_box=1320,971,1488,1063 size=700x383 on=G02
2026-12-02 08:09:36 UTC  CROP  P20 P20_c01.jpg scan_box=139,471,491,950 size=514x700 on=page.jpg
2026-12-02 08:09:36 UTC  CROP  P20 P20_c02.jpg scan_box=3,774,351,1261 size=500x700 on=page.jpg
2026-12-02 08:11:42 UTC  READINGS  places=16 letters=31 seen_sha256=653cca3a8dab58c358b4dc482117a5f0201347644974a240d1af30e2b5647af8
2026-12-02 08:13:33 UTC  CROP  P01 P01_c02.jpg scan_box=521,58,561,127 size=406x700
2026-12-02 08:13:33 UTC  CROP  P09 P09_c02.jpg scan_box=1344,826,1390,894 size=474x700
2026-12-02 08:13:33 UTC  CROP  P20 P20_c03.jpg scan_box=215,546,491,878 size=582x700 on=page.jpg
2026-12-02 08:14:18 UTC  CROP  P20 P20_c04.jpg scan_box=0,538,323,850 size=700x676 on=page.jpg
2026-12-02 08:15:53 UTC  APPLY  places=16 changed=4 page_sha256=228f58ca864f99518ac58afb739ce150e82a4e92275a4eae66d42723784cfe0a answers_sha256=01592e76e14e0a0c758d5b5d30df459e2e69e0b503db58d67be932e77c8557b5 unknown_commands=0
2026-12-02 08:15:54 UTC  DONE  all conditions hold
```

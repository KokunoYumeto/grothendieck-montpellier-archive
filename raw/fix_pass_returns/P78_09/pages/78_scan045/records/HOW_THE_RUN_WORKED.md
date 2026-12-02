# How the run worked: P78_09_78_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_09_78_045

Page: cote 78, scan 45. Written by tools/done.py from out/progress.log, 2026-12-02 08:12:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 9 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:43:24 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=19
2026-12-02 07:58:01 UTC  CROP  P02 P02_c01.jpg scan_box=1145,17,1303,62 size=700x199
2026-12-02 07:58:02 UTC  CROP  P02 P02_c02.jpg scan_box=1334,55,1661,141 size=700x184
2026-12-02 07:58:02 UTC  CROP  P03 P03_c01.jpg scan_box=220,146,280,198 size=700x607
2026-12-02 07:58:02 UTC  CROP  P04 P04_c01.jpg scan_box=899,124,1019,207 size=700x484
2026-12-02 07:58:02 UTC  CROP  P04 P04_c02.jpg scan_box=1041,131,1135,201 size=700x521
2026-12-02 07:58:02 UTC  CROP  P05 P05_c01.jpg scan_box=1476,138,1541,203 size=700x700
2026-12-02 07:58:02 UTC  CROP  P06 P06_c01.jpg scan_box=341,226,433,278 size=700x396
2026-12-02 07:58:02 UTC  CROP  P07 P07_c01.jpg scan_box=937,222,1205,288 size=700x172
2026-12-02 07:58:03 UTC  CROP  P11 P11_c01.jpg scan_box=982,737,1272,833 size=700x232
2026-12-02 07:58:03 UTC  CROP  P12 P12_c01.jpg scan_box=1472,792,1586,856 size=700x393
2026-12-02 07:58:03 UTC  CROP  P14 P14_c01.jpg scan_box=325,1155,403,1224 size=700x619
2026-12-02 07:58:03 UTC  CROP  P15 P15_c01.jpg scan_box=450,1151,583,1227 size=700x400
2026-12-02 07:58:03 UTC  CROP  P16 P16_c01.jpg scan_box=1041,1481,1208,1590 size=700x457
2026-12-02 07:58:03 UTC  CROP  P17 P17_c01.jpg scan_box=1288,1850,1580,1960 size=700x264
2026-12-02 07:58:03 UTC  CROP  P18 P18_c01.jpg scan_box=1072,2177,1401,2268 size=700x194
2026-12-02 07:58:03 UTC  CROP  P19 P19_c01.jpg scan_box=507,2277,1056,2341 size=700x82
2026-12-02 07:58:04 UTC  CROP  P19 P19_c02.jpg scan_box=985,2251,1148,2315 size=700x275
2026-12-02 07:58:04 UTC  CROP  P19 P19_c03.jpg scan_box=1119,2259,1655,2341 size=700x107
2026-12-02 07:59:25 UTC  READINGS  places=16 letters=32 seen_sha256=410b2847f818a1e1546db2c5088313bea4d4450bc551ff522c592eaa6f449050
2026-12-02 08:02:31 UTC  APPLY  places=16 changed=4 page_sha256=2079772f12a579e1f047c159f4fab8e4d05edcb033d2d69a46549e281eabfd0e answers_sha256=9a0495d6253f5ec7faeb8ca3bf1792f4ecd0f92413309b143d0dae2eb450b8ef unknown_commands=0
2026-12-02 08:02:31 UTC  DONE  all conditions hold
2026-12-02 08:11:05 UTC  APPLY  places=16 changed=4 page_sha256=2079772f12a579e1f047c159f4fab8e4d05edcb033d2d69a46549e281eabfd0e answers_sha256=7ec77d3ad57b7c6674cb67df62505a35168fca72f6eeda0160efb7aa33115469 unknown_commands=0
2026-12-02 08:11:05 UTC  DONE  all conditions hold
2026-12-02 08:12:24 UTC  DONE  all conditions hold
```

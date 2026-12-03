# How the run worked: Q57_21_57_109

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_21_57_109

Page: cote 57, scan 109. Written by tools/done.py from out/progress.log, 2026-12-03 15:35:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:37 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=21
2026-12-03 15:30:52 UTC  CROP  P01 P01_c01.jpg scan_box=809,107,937,175 size=700x372
2026-12-03 15:30:53 UTC  CROP  P02 P02_c01.jpg scan_box=956,108,1076,177 size=700x402
2026-12-03 15:30:53 UTC  CROP  P02 P02_c02.jpg scan_box=1132,78,1370,215 size=700x403
2026-12-03 15:30:53 UTC  CROP  P05 P05_c01.jpg scan_box=570,579,848,684 size=700x264
2026-12-03 15:30:53 UTC  CROP  P07 P07_c01.jpg scan_box=506,808,1139,902 size=700x104
2026-12-03 15:30:54 UTC  CROP  P09 P09_c01.jpg scan_box=891,928,1040,1010 size=700x385
2026-12-03 15:30:54 UTC  CROP  P14 P14_c01.jpg scan_box=1034,1378,1196,1471 size=700x402
2026-12-03 15:30:54 UTC  CROP  P15 P15_c01.jpg scan_box=1492,1547,1607,1627 size=700x487
2026-12-03 15:30:54 UTC  CROP  P16 P16_c01.jpg scan_box=634,1755,751,1846 size=700x544 on=G04
2026-12-03 15:30:55 UTC  CROP  P17 P17_c01.jpg scan_box=1149,1694,1614,1788 size=700x142
2026-12-03 15:30:55 UTC  CROP  P17 P17_c02.jpg scan_box=612,1822,1101,1968 size=700x209
2026-12-03 15:30:55 UTC  CROP  P18 P18_c01.jpg scan_box=468,1987,763,2069 size=700x195
2026-12-03 15:30:55 UTC  CROP  P19 P19_c01.jpg scan_box=900,1970,1018,2054 size=700x498
2026-12-03 15:30:56 UTC  CROP  P20 P20_c01.jpg scan_box=1155,1971,1342,2055 size=700x314
2026-12-03 15:30:56 UTC  CROP  P21 P21_c01.jpg scan_box=471,2042,781,2131 size=700x201
2026-12-03 15:30:56 UTC  CROP  P22 P22_c01.jpg scan_box=48,1748,441,2115 size=700x654 on=G04
2026-12-03 15:32:42 UTC  READINGS  places=14 letters=27 seen_sha256=15621134496707d83ef2cf5c94654490b7a92d80452cabade68fec8a89f7f0d0
2026-12-03 15:34:12 UTC  CROP  X01 X01_c01.jpg scan_box=792,1138,1424,1264 size=700x140 on=page.jpg
2026-12-03 15:35:02 UTC  APPLY  places=14 changed=9 page_sha256=d9d875e8defe7e1744320acefa9203286bc795092c19bcc8faeb69b50cdee6c5 answers_sha256=bc3bcbe267b0f9b86f2150a5babce60aa1bfbfcc8ea79b2539c12a770763a76f unknown_commands=0
2026-12-03 15:35:02 UTC  DONE  all conditions hold
```

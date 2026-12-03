# How the run worked: Q157x2_07_157-2_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_07_157-2_033

Page: cote 157-2, scan 33. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:31 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=19
2026-12-03 15:35:24 UTC  CROP  P01 P01_c01.jpg scan_box=688,124,811,205 size=700x461
2026-12-03 15:35:26 UTC  CROP  P02 P02_c01.jpg scan_box=1128,132,1219,206 size=700x569
2026-12-03 15:35:28 UTC  CROP  P03 P03_c01.jpg scan_box=623,241,1149,351 size=700x146
2026-12-03 15:35:29 UTC  CROP  P04 P04_c01.jpg scan_box=1138,363,1483,434 size=700x144
2026-12-03 15:35:32 UTC  CROP  P05 P05_c01.jpg scan_box=1060,400,1639,542 size=700x172
2026-12-03 15:35:33 UTC  CROP  P08 P08_c01.jpg scan_box=324,749,776,818 size=700x107
2026-12-03 15:35:34 UTC  CROP  P09 P09_c01.jpg scan_box=640,787,1092,846 size=700x91
2026-12-03 15:35:35 UTC  CROP  P12 P12_c01.jpg scan_box=1011,1372,1179,1472 size=700x417
2026-12-03 15:35:37 UTC  CROP  P12 P12_c02.jpg scan_box=642,1308,900,1390 size=700x222
2026-12-03 15:35:38 UTC  CROP  P13 P13_c01.jpg scan_box=632,1683,777,1776 size=700x449
2026-12-03 15:35:39 UTC  CROP  P15 P15_c01.jpg scan_box=288,2100,678,2208 size=700x194
2026-12-03 15:35:41 UTC  CROP  P16 P16_c01.jpg scan_box=1346,2064,1625,2150 size=700x216
2026-12-03 15:35:42 UTC  CROP  P18 P18_c01.jpg scan_box=816,2156,1268,2268 size=700x173
2026-12-03 15:35:43 UTC  CROP  P19 P19_c01.jpg scan_box=1449,2192,1642,2270 size=700x283
2026-12-03 15:37:16 UTC  READINGS  places=13 letters=13 seen_sha256=a8a260609f77724a440aff0f2f877247efbf10d6ed3a0c8234d34fe1657c5ae4
2026-12-03 15:38:29 UTC  CROP  X01 X01_c01.jpg scan_box=1290,621,1510,697 size=700x242 on=G02
2026-12-03 15:39:45 UTC  APPLY  places=13 changed=10 page_sha256=ed066c11139017f20350a25a108cf0eed8c30250eec478af26b4f380a9e75043 answers_sha256=c0b82ae4d134771c46cd6f0822e5c884224f2b3057f5abbee6f0ee26f2e4a8df unknown_commands=0
2026-12-03 15:39:45 UTC  DONE  all conditions hold
2026-12-03 16:00:15 UTC  DONE  all conditions hold
```

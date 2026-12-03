# How the run worked: Q157x1_21_157-1_105

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_21_157-1_105

Page: cote 157-1, scan 105. Written by tools/done.py from out/progress.log, 2026-12-03 16:26:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 1 |
| low | 6 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:02:56 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=17
2026-12-03 16:03:58 UTC  CROP  P03 P03_c01.jpg scan_box=1139,187,1527,298 size=700x200
2026-12-03 16:03:58 UTC  CROP  P04 P04_c01.jpg scan_box=957,281,1122,346 size=700x276
2026-12-03 16:03:58 UTC  CROP  P05 P05_c01.jpg scan_box=557,534,704,616 size=700x390
2026-12-03 16:03:58 UTC  CROP  P06 P06_c01.jpg scan_box=1221,1061,1326,1107 size=700x307
2026-12-03 16:03:58 UTC  CROP  P07 P07_c01.jpg scan_box=1032,1092,1233,1165 size=700x254
2026-12-03 16:03:59 UTC  CROP  P08 P08_c01.jpg scan_box=408,1483,466,1556 size=556x700
2026-12-03 16:03:59 UTC  CROP  P09 P09_c01.jpg scan_box=996,1580,1099,1655 size=700x510
2026-12-03 16:03:59 UTC  CROP  P12 P12_c01.jpg scan_box=1479,1888,1665,1997 size=700x410
2026-12-03 16:03:59 UTC  CROP  P12 P12_c02.jpg scan_box=269,2012,767,2123 size=700x156
2026-12-03 16:03:59 UTC  CROP  P15 P15_c01.jpg scan_box=1228,2098,1303,2203 size=500x700 on=G05
2026-12-03 16:04:00 UTC  CROP  P16 P16_c01.jpg scan_box=1427,2176,1639,2276 size=700x330
2026-12-03 16:04:00 UTC  CROP  P18 P18_c01.jpg scan_box=18,1438,252,1715 size=591x700 on=G03
2026-12-03 16:06:47 UTC  CROP  P18 P18_c02.jpg scan_box=121,1397,271,1537 size=700x653 on=G03
2026-12-03 16:07:26 UTC  READINGS  places=11 letters=11 seen_sha256=f92f881ff5dac113d0534859a16498aaf8bc66c9c4dc9b7f68b3b678b159293d
2026-12-03 16:10:09 UTC  CROP  P18 P18_c03.jpg scan_box=93,1536,233,1685 size=658x700 on=G03
2026-12-03 16:11:37 UTC  APPLY  places=11 changed=10 page_sha256=4e907032bab43eeaf85672cc20b163d2d425172044670c845e448b489ec71dc8 answers_sha256=580cdd0362c5826bd225492c5641157769bef909c04a11a47ff7944b8b1caefa unknown_commands=0
2026-12-03 16:11:37 UTC  DONE  all conditions hold
2026-12-03 16:26:04 UTC  DONE  all conditions hold
```

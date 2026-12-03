# How the run worked: Q157x4_32_157-4_162

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_32_157-4_162

Page: cote 157-4, scan 162. Written by tools/done.py from out/progress.log, 2026-12-03 19:09:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:01:19 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=18
2026-12-03 19:02:23 UTC  CROP  P01 P01_c01.jpg scan_box=465,93,695,172 size=700x240
2026-12-03 19:02:23 UTC  CROP  P05 P05_c01.jpg scan_box=813,516,1048,609 size=700x277
2026-12-03 19:02:23 UTC  CROP  P08 P08_c01.jpg scan_box=293,957,400,1021 size=700x419
2026-12-03 19:02:23 UTC  CROP  P12 P12_c01.jpg scan_box=1302,1421,1431,1497 size=700x412
2026-12-03 19:02:24 UTC  CROP  P15 P15_c01.jpg scan_box=509,1902,862,2026 size=700x246
2026-12-03 19:02:24 UTC  CROP  P15 P15_c02.jpg scan_box=894,1882,1370,2046 size=700x241
2026-12-03 19:02:24 UTC  CROP  P16 P16_c01.jpg scan_box=411,2230,537,2297 size=700x372
2026-12-03 19:02:24 UTC  CROP  P17 P17_c01.jpg scan_box=1436,2124,1607,2208 size=700x344
2026-12-03 19:02:24 UTC  CROP  P18 P18_c01.jpg scan_box=729,2244,1135,2329 size=700x147
2026-12-03 19:04:32 UTC  CROP  P19 P19_c01.jpg scan_box=23,965,367,1536 size=422x700 on=page.jpg
2026-12-03 19:04:32 UTC  CROP  P19 P19_c02.jpg scan_box=15,363,367,993 size=391x700 on=page.jpg
2026-12-03 19:05:33 UTC  READINGS  places=9 letters=9 seen_sha256=37d0c2812cef3113d568127f90218e6eef6127d8c9d32419285ab24ffdf9f3bd
2026-12-03 19:07:46 UTC  CROP  X01 X01_c01.jpg scan_box=1237,782,1340,859 size=700x523 on=G02
2026-12-03 19:09:40 UTC  APPLY  places=9 changed=8 page_sha256=2ab9b234f456d8de7f50c957b364e33ff95f67b31f21c3e0af3807149d7ac7ed answers_sha256=4d905d946ccb25280a78680d2548e3fc203d85adcb49e2e941319eb1d9fdfcb8 unknown_commands=0
2026-12-03 19:09:40 UTC  DONE  all conditions hold
```

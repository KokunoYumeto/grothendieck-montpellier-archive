# How the run worked: Q157x5a_15_157-5_604

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_15_157-5_604

Page: cote 157-5, scan 604. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:40:16 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=16
2026-12-03 15:41:13 UTC  CROP  P01 P01_c01.jpg scan_box=496,134,712,237 size=700x334
2026-12-03 15:41:13 UTC  CROP  P01 P01_c02.jpg scan_box=529,234,733,333 size=700x340
2026-12-03 15:41:13 UTC  CROP  P02 P02_c01.jpg scan_box=530,324,786,444 size=700x328
2026-12-03 15:41:14 UTC  CROP  P02 P02_c02.jpg scan_box=1127,276,1477,391 size=700x230
2026-12-03 15:41:14 UTC  CROP  P04 P04_c01.jpg scan_box=713,615,829,696 size=700x489
2026-12-03 15:41:14 UTC  CROP  P05 P05_c01.jpg scan_box=415,761,553,841 size=700x406
2026-12-03 15:41:15 UTC  CROP  P07 P07_c01.jpg scan_box=686,846,904,949 size=700x331
2026-12-03 15:41:15 UTC  CROP  P10 P10_c01.jpg scan_box=1435,1044,1575,1141 size=700x485
2026-12-03 15:41:15 UTC  CROP  P12 P12_c01.jpg scan_box=733,1910,942,2005 size=700x318
2026-12-03 15:41:15 UTC  CROP  P14 P14_c01.jpg scan_box=828,2086,1030,2156 size=700x243
2026-12-03 15:42:57 UTC  CROP  P16 P16_c01.jpg scan_box=789,2221,950,2317 size=700x417
2026-12-03 15:43:16 UTC  READINGS  places=8 letters=8 seen_sha256=6005d6ebf796f65bd16af542520300184e141475cae97c08a2c2b147524e5da3
2026-12-03 15:45:35 UTC  CROP  X01 X01_c01.jpg scan_box=1229,574,1319,663 size=700x692 on=G01
2026-12-03 15:45:36 UTC  CROP  X02 X02_c01.jpg scan_box=780,1062,877,1146 size=700x606 on=G02
2026-12-03 15:45:36 UTC  CROP  X03 X03_c01.jpg scan_box=921,1790,1017,1882 size=700x671 on=G03
2026-12-03 15:45:37 UTC  CROP  X04 X04_c01.jpg scan_box=1182,2212,1270,2289 size=700x612 on=G04
2026-12-03 15:52:02 UTC  APPLY  places=8 changed=12 page_sha256=1ab8ee5932faf9ce8b1036c04c1821a0d1ebd7fbad929905dc5bf4d504cf3a0b answers_sha256=a90efc5c4189fd75d1161bc5b24f82faea6b7e7d9c5b0975cbec4823184710d5 unknown_commands=0
2026-12-03 15:52:02 UTC  DONE  all conditions hold
2026-12-03 15:58:47 UTC  DONE  all conditions hold
```

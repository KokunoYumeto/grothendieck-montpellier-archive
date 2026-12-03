# How the run worked: Q157x1_08_157-1_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_08_157-1_038

Page: cote 157-1, scan 38. Written by tools/done.py from out/progress.log, 2026-12-03 15:45:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:41:20 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=23
2026-12-03 15:42:08 UTC  CROP  P01 P01_c01.jpg scan_box=755,94,956,198 size=700x362
2026-12-03 15:42:08 UTC  CROP  P02 P02_c01.jpg scan_box=1218,140,1592,206 size=700x124
2026-12-03 15:42:09 UTC  CROP  P07 P07_c01.jpg scan_box=275,682,483,798 size=700x390
2026-12-03 15:42:09 UTC  CROP  P11 P11_c01.jpg scan_box=258,863,641,1015 size=700x278
2026-12-03 15:42:09 UTC  CROP  P12 P12_c01.jpg scan_box=1326,808,1478,882 size=700x341
2026-12-03 15:42:10 UTC  CROP  P16 P16_c01.jpg scan_box=737,1224,876,1302 size=700x393
2026-12-03 15:42:10 UTC  CROP  P17 P17_c01.jpg scan_box=1049,1213,1259,1328 size=700x383
2026-12-03 15:42:10 UTC  CROP  P18 P18_c01.jpg scan_box=716,1489,992,1588 size=700x251
2026-12-03 15:42:11 UTC  CROP  P22 P22_c01.jpg scan_box=1379,2172,1559,2246 size=700x288
2026-12-03 15:42:11 UTC  CROP  P23 P23_c01.jpg scan_box=356,2278,535,2329 size=700x199
2026-12-03 15:42:11 UTC  CROP  P24 P24_c01.jpg scan_box=0,363,364,804 size=578x700 on=page.jpg
2026-12-03 15:43:15 UTC  CROP  P24 P24_c02.jpg scan_box=75,319,376,504 size=700x430 on=page.jpg
2026-12-03 15:43:42 UTC  READINGS  places=11 letters=11 seen_sha256=74f60598df15a1b5650a72c226ab6cb84dab38d7df71561e5e50c24519efa0f0
2026-12-03 15:44:19 UTC  CROP  P24 P24_c03.jpg scan_box=191,435,352,636 size=561x700 on=page.jpg
2026-12-03 15:45:26 UTC  APPLY  places=11 changed=12 page_sha256=24931f8a0bd9ae9e3bf2953a88bec5690c1c1dea25761db07241a2a8e26cc05d answers_sha256=277b9622cd4ef4abab1401f382384b65506aa9c6826a530ede7056c02a58df43 unknown_commands=0
2026-12-03 15:45:26 UTC  DONE  all conditions hold
```

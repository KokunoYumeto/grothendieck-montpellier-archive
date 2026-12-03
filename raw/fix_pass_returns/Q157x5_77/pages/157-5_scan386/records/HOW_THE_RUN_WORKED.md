# How the run worked: Q157x5_77_157-5_386

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_77_157-5_386

Page: cote 157-5, scan 386. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| open | 11 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| low | 7 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:13:43 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=33
2026-12-03 20:13:56 UTC  CROP  P04 P04_c01.jpg scan_box=1038,644,1338,770 size=700x294
2026-12-03 20:13:57 UTC  CROP  P10 P10_c01.jpg scan_box=330,1262,871,1374 size=700x145
2026-12-03 20:13:57 UTC  CROP  P12 P12_c01.jpg scan_box=1089,1707,1534,1817 size=700x173
2026-12-03 20:13:57 UTC  CROP  P13 P13_c01.jpg scan_box=649,1813,912,1913 size=700x266
2026-12-03 20:13:57 UTC  CROP  P14 P14_c01.jpg scan_box=944,1788,1231,1894 size=700x259
2026-12-03 20:13:57 UTC  CROP  P15 P15_c01.jpg scan_box=1234,1760,1543,1874 size=700x258
2026-12-03 20:13:57 UTC  CROP  P16 P16_c01.jpg scan_box=855,1862,1151,1945 size=700x196
2026-12-03 20:13:57 UTC  CROP  P19 P19_c01.jpg scan_box=416,1918,983,2032 size=700x141
2026-12-03 20:13:57 UTC  CROP  P20 P20_c01.jpg scan_box=226,2013,517,2090 size=700x185
2026-12-03 20:13:57 UTC  CROP  P21 P21_c01.jpg scan_box=912,1965,1298,2080 size=700x209
2026-12-03 20:13:57 UTC  CROP  P28 P28_c01.jpg scan_box=283,2259,466,2360 size=700x386
2026-12-03 20:13:57 UTC  CROP  P29 P29_c01.jpg scan_box=480,2256,764,2333 size=700x190
2026-12-03 20:13:58 UTC  CROP  P33 P33_c01.jpg scan_box=1567,2268,1676,2367 size=700x636
2026-12-03 20:14:14 UTC  READINGS  places=11 letters=11 seen_sha256=2b6af49597516c444a290467f65f2175550eb433466ca552b0002e90e3f2cdfd
2026-12-03 20:14:47 UTC  APPLY  places=11 changed=2 page_sha256=1ee4eb5289b84da8bd4478febaba11038f6c4096030825ff3530483b79521723 answers_sha256=a17332b44bd63e8a3a671f5f3e01532eadcaee2e165b227525be0f6a2724ea24 unknown_commands=0
2026-12-03 20:14:47 UTC  DONE  all conditions hold
2026-12-03 20:18:02 UTC  DONE  all conditions hold
```

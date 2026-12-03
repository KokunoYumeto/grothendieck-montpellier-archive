# How the run worked: Q157x5_38_157-5_193

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_38_157-5_193

Page: cote 157-5, scan 193. Written by tools/done.py from out/progress.log, 2026-12-03 16:23:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:00:42 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=23
2026-12-03 16:01:52 UTC  CROP  P04 P04_c01.jpg scan_box=287,472,359,546 size=681x700
2026-12-03 16:01:52 UTC  CROP  P04 P04_c02.jpg scan_box=508,454,959,542 size=700x137
2026-12-03 16:01:53 UTC  CROP  P11 P11_c01.jpg scan_box=295,1116,499,1220 size=700x357
2026-12-03 16:01:53 UTC  CROP  P12 P12_c01.jpg scan_box=916,1141,1057,1246 size=700x521
2026-12-03 16:01:54 UTC  CROP  P16 P16_c01.jpg scan_box=555,1661,1165,1789 size=700x147
2026-12-03 16:01:54 UTC  CROP  P16 P16_c02.jpg scan_box=1149,1588,1527,1683 size=700x176
2026-12-03 16:01:55 UTC  CROP  P18 P18_c01.jpg scan_box=637,1973,698,2043 size=610x700
2026-12-03 16:01:55 UTC  CROP  P20 P20_c01.jpg scan_box=222,2037,456,2155 size=700x353
2026-12-03 16:01:56 UTC  CROP  P21 P21_c01.jpg scan_box=693,2003,1171,2104 size=700x148
2026-12-03 16:01:56 UTC  CROP  P22 P22_c01.jpg scan_box=1126,2058,1669,2192 size=700x173
2026-12-03 16:01:57 UTC  CROP  P24 P24_c01.jpg scan_box=6,2029,262,2274 size=700x670
2026-12-03 16:01:58 UTC  CROP  P24 P24_c02.jpg scan_box=5,2188,308,2351 size=700x377
2026-12-03 16:04:01 UTC  READINGS  places=9 letters=9 seen_sha256=3ef69b2d0c71a6cc1f8f24852cdfcf503dcb4759be6964ca488a6d53d341064b
2026-12-03 16:05:21 UTC  CROP  P15 P15_c01.jpg scan_box=969,1359,1247,1517 size=700x398
2026-12-03 16:07:06 UTC  CROP  X01 X01_c01.jpg scan_box=979,1671,1171,1760 size=700x324 on=G03
2026-12-03 16:09:08 UTC  APPLY  places=9 changed=8 page_sha256=42ec0b828b998881358250a349bfbbb9cebdab3b5cd6514f179ef5f06236dc06 answers_sha256=c14d69989347f8fa33dfa533b37f148b75cd0df0967913b8aff1d3fe3240b6a9 unknown_commands=1
2026-12-03 16:09:08 UTC  DONE  all conditions hold
2026-12-03 16:23:27 UTC  DONE  all conditions hold
```

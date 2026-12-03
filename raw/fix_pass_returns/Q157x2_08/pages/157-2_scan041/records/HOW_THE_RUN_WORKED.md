# How the run worked: Q157x2_08_157-2_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_08_157-2_041

Page: cote 157-2, scan 41. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:55:19 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=25
2026-12-03 15:56:32 UTC  CROP  P01 P01_c01.jpg scan_box=701,89,808,146 size=700x373
2026-12-03 15:56:32 UTC  CROP  P02 P02_c01.jpg scan_box=868,170,945,238 size=700x618
2026-12-03 15:56:32 UTC  CROP  P03 P03_c01.jpg scan_box=855,312,1022,370 size=700x243
2026-12-03 15:56:33 UTC  CROP  P04 P04_c01.jpg scan_box=886,449,1043,522 size=700x325
2026-12-03 15:56:33 UTC  CROP  P07 P07_c01.jpg scan_box=246,885,483,969 size=700x248
2026-12-03 15:56:33 UTC  CROP  P12 P12_c01.jpg scan_box=677,1341,754,1429 size=612x700
2026-12-03 15:56:33 UTC  CROP  P13 P13_c01.jpg scan_box=229,1579,664,1670 size=700x146
2026-12-03 15:56:33 UTC  CROP  P18 P18_c01.jpg scan_box=796,1915,989,2005 size=700x326
2026-12-03 15:56:34 UTC  CROP  P19 P19_c01.jpg scan_box=1283,1995,1383,2081 size=700x602
2026-12-03 15:56:34 UTC  CROP  P20 P20_c01.jpg scan_box=1101,2120,1367,2213 size=700x245
2026-12-03 15:56:34 UTC  CROP  P22 P22_c01.jpg scan_box=439,2229,667,2310 size=700x249
2026-12-03 15:56:34 UTC  CROP  P23 P23_c01.jpg scan_box=701,2217,825,2290 size=700x412
2026-12-03 15:56:34 UTC  CROP  P24 P24_c01.jpg scan_box=300,2279,558,2344 size=700x176
2026-12-03 15:58:14 UTC  CROP  P12 P12_c02.jpg scan_box=757,1345,995,1443 size=700x288
2026-12-03 15:58:14 UTC  CROP  P24 P24_c02.jpg scan_box=429,2283,703,2343 size=700x153
2026-12-03 15:58:14 UTC  CROP  X01 X01_c01.jpg scan_box=943,727,1078,844 size=700x607 on=G02
2026-12-03 15:59:10 UTC  READINGS  places=13 letters=13 seen_sha256=bd615e435a2a27d2874043cbd9f0add01c61b70929ec7be89ba93e93b35f3d01
2026-12-03 16:01:40 UTC  CROP  X02 X02_c01.jpg scan_box=220,1658,365,1818 size=634x700 on=G04
2026-12-03 16:03:19 UTC  APPLY  places=13 changed=11 page_sha256=4415b5fff0c970ee6f2186dbb3d811d232e49f443f495f806d422b5df0df1a6b answers_sha256=f49432c33c3e23ac25cdf9f75712140be32ab3e8a8a16efb1f46371fd07df9d7 unknown_commands=0
2026-12-03 16:03:19 UTC  DONE  all conditions hold
```

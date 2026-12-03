# How the run worked: Q157x5_82_157-5_413

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_82_157-5_413

Page: cote 157-5, scan 413. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:38:43 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=26
2026-12-03 15:39:56 UTC  CROP  P01 P01_c01.jpg scan_box=1476,108,1583,175 size=700x438
2026-12-03 15:39:57 UTC  CROP  P02 P02_c01.jpg scan_box=976,210,1104,306 size=700x525
2026-12-03 15:39:58 UTC  CROP  P04 P04_c01.jpg scan_box=1390,181,1621,271 size=700x273
2026-12-03 15:39:59 UTC  CROP  P10 P10_c01.jpg scan_box=1307,481,1549,601 size=700x347
2026-12-03 15:40:00 UTC  CROP  P12 P12_c01.jpg scan_box=944,861,1046,921 size=700x412
2026-12-03 15:40:00 UTC  CROP  P16 P16_c01.jpg scan_box=506,1774,1042,1948 size=700x227
2026-12-03 15:40:01 UTC  CROP  P17 P17_c01.jpg scan_box=1576,1723,1663,1824 size=603x700
2026-12-03 15:40:02 UTC  CROP  P18 P18_c01.jpg scan_box=224,2013,447,2127 size=700x358
2026-12-03 15:40:02 UTC  CROP  P19 P19_c01.jpg scan_box=448,2081,611,2201 size=700x515
2026-12-03 15:40:03 UTC  CROP  P20 P20_c01.jpg scan_box=1362,1963,1513,2074 size=700x515
2026-12-03 15:40:03 UTC  CROP  P22 P22_c01.jpg scan_box=1357,2088,1464,2174 size=700x563
2026-12-03 15:40:04 UTC  CROP  P26 P26_c01.jpg scan_box=1507,2148,1605,2249 size=679x700
2026-12-03 15:41:34 UTC  CROP  P16 P16_c02.jpg scan_box=821,1792,964,1936 size=695x700
2026-12-03 15:41:34 UTC  CROP  P24 P24_c01.jpg scan_box=307,2237,634,2343 size=700x227 on=G03
2026-12-03 15:42:59 UTC  READINGS  places=12 letters=12 seen_sha256=70cd215189c0dd70d5393205c0d6315bde2ba78c5eccf88a1ea4eb69c309c2a5
2026-12-03 15:43:57 UTC  CROP  X01 X01_c01.jpg scan_box=366,2250,611,2343 size=700x266 on=G03
2026-12-03 15:44:55 UTC  APPLY  places=12 changed=11 page_sha256=487476c03fa38299578d4b37ac1b8795467353b3aca21ff1f40baf4d4a72edbb answers_sha256=07b8ddbbdec05b54f4dadf31bd5cb11fc9434a84e76a8ec406b989b0ec467b91 unknown_commands=0
2026-12-03 15:44:55 UTC  DONE  all conditions hold
2026-12-03 15:55:41 UTC  APPLY  places=12 changed=11 page_sha256=c1a621ac7c0e75cf29cdfc6cee06fbc3293f7dfa38189cc0512dfe7b2d89873a answers_sha256=bec982d22a3ac3a95fd6a76398d760e3fe339c176f5aad4e454a2530988d90ad unknown_commands=0
2026-12-03 15:55:41 UTC  DONE  all conditions hold
2026-12-03 16:06:51 UTC  DONE  all conditions hold
```

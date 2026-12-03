# How the run worked: Q157x5_69_157-5_349

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_69_157-5_349

Page: cote 157-5, scan 349. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:56:28 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=12
2026-12-03 15:57:25 UTC  CROP  P01 P01_c01.jpg scan_box=953,22,1255,131 size=700x253
2026-12-03 15:57:25 UTC  CROP  P03 P03_c01.jpg scan_box=231,498,469,628 size=700x382
2026-12-03 15:57:25 UTC  CROP  P04 P04_c01.jpg scan_box=1112,377,1669,544 size=700x210
2026-12-03 15:57:26 UTC  CROP  P05 P05_c01.jpg scan_box=902,629,1573,769 size=700x146 on=G02
2026-12-03 15:57:26 UTC  CROP  P06 P06_c01.jpg scan_box=622,825,939,951 size=700x278
2026-12-03 15:57:26 UTC  CROP  P07 P07_c01.jpg scan_box=911,906,1242,1036 size=700x275
2026-12-03 15:57:26 UTC  CROP  P10 P10_c01.jpg scan_box=740,1554,849,1659 size=700x674
2026-12-03 15:57:26 UTC  CROP  P11 P11_c01.jpg scan_box=695,1700,875,1784 size=700x327
2026-12-03 15:57:27 UTC  CROP  P12 P12_c01.jpg scan_box=703,1903,919,1999 size=700x311
2026-12-03 15:57:27 UTC  CROP  P13 P13_c01.jpg scan_box=7,191,335,630 size=523x700 on=page.jpg
2026-12-03 16:00:06 UTC  READINGS  places=10 letters=10 seen_sha256=ae1ebaa0d44fbb9e42d93e5e119d0659d87ff83edc6008d00da947a5a894a017
2026-12-03 16:01:38 UTC  CROP  P11 P11_c02.jpg scan_box=451,1713,630,1828 size=700x450 on=G03
2026-12-03 16:01:38 UTC  CROP  X02 X02_c01.jpg scan_box=394,2118,1053,2258 size=700x149 on=page.jpg
2026-12-03 16:01:39 UTC  CROP  X01 X01_c01.jpg scan_box=953,2007,1270,2122 size=700x254 on=G04
2026-12-03 16:03:36 UTC  APPLY  places=10 changed=11 page_sha256=1bf3229ac7bc40eada51e9a087c5b1234ff2183852f6d056e8947eb6e5930ccd answers_sha256=65c4c8cd8017d152d4659ec41c36bab1f9b67cc377275ecc1104e6c43984fc6c unknown_commands=0
2026-12-03 16:03:36 UTC  DONE  all conditions hold
2026-12-03 16:04:17 UTC  DONE  all conditions hold
```

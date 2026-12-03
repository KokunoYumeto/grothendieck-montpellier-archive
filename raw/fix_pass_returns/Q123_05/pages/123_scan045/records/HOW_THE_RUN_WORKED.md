# How the run worked: Q123_05_123_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q123_05_123_045

Page: cote 123, scan 45. Written by tools/done.py from out/progress.log, 2026-12-03 09:05:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 8 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:52:07 UTC  PLACES  places=19 pictures=5 his=8 placed_by_map=28
2026-12-03 08:52:59 UTC  CROP  P05 P05_c01.jpg scan_box=1202,238,1404,328 size=700x312
2026-12-03 08:52:59 UTC  CROP  P06 P06_c01.jpg scan_box=467,653,846,727 size=700x137
2026-12-03 08:52:59 UTC  CROP  P07 P07_c01.jpg scan_box=447,805,883,895 size=700x144
2026-12-03 08:52:59 UTC  CROP  P08 P08_c01.jpg scan_box=544,900,611,978 size=601x700
2026-12-03 08:52:59 UTC  CROP  P09 P09_c01.jpg scan_box=804,863,884,972 size=514x700
2026-12-03 08:53:00 UTC  CROP  P10 P10_c01.jpg scan_box=1421,872,1546,956 size=700x470
2026-12-03 08:53:00 UTC  CROP  P11 P11_c01.jpg scan_box=449,974,703,1051 size=700x212
2026-12-03 08:53:00 UTC  CROP  P12 P12_c01.jpg scan_box=800,985,865,1035 size=700x538
2026-12-03 08:53:00 UTC  CROP  P14 P14_c01.jpg scan_box=510,1146,574,1226 size=560x700
2026-12-03 08:53:00 UTC  CROP  P16 P16_c01.jpg scan_box=374,1242,437,1307 size=678x700
2026-12-03 08:53:00 UTC  CROP  P18 P18_c01.jpg scan_box=286,1293,557,1417 size=700x320
2026-12-03 08:53:01 UTC  CROP  P19 P19_c01.jpg scan_box=492,1482,1078,1568 size=700x103
2026-12-03 08:53:01 UTC  CROP  P20 P20_c01.jpg scan_box=1299,1476,1642,1552 size=700x155
2026-12-03 08:53:01 UTC  CROP  P22 P22_c01.jpg scan_box=807,1622,1155,1711 size=700x179
2026-12-03 08:53:01 UTC  CROP  P23 P23_c01.jpg scan_box=1316,1716,1473,1797 size=700x361
2026-12-03 08:53:01 UTC  CROP  P24 P24_c01.jpg scan_box=309,1849,428,1919 size=700x412
2026-12-03 08:53:02 UTC  CROP  P25 P25_c01.jpg scan_box=1425,1793,1509,1867 size=700x617
2026-12-03 08:53:02 UTC  CROP  P26 P26_c01.jpg scan_box=1091,1876,1254,1960 size=700x361
2026-12-03 08:53:02 UTC  CROP  P29 P29_c01.jpg scan_box=30,700,219,781 size=700x300 on=G02
2026-12-03 08:53:57 UTC  READINGS  places=19 letters=38 seen_sha256=9c99a9faa3084f038ffea05ac64efb2d11f6e016a6501d3cd6a91ecaf00d9d55
2026-12-03 08:54:50 UTC  CROP  P23 P23_c02.jpg scan_box=393,1742,836,1844 size=700x161 on=G04
2026-12-03 08:54:50 UTC  CROP  X01 X01_c01.jpg scan_box=791,408,1181,504 size=700x172 on=page.jpg
2026-12-03 08:55:10 UTC  CROP  X01 X01_c02.jpg scan_box=1075,412,1431,507 size=700x187 on=page.jpg
2026-12-03 08:56:08 UTC  APPLY  places=19 changed=6 page_sha256=cfb2dbb532b0ca35e53fb64cc19856fad9885adc98a121de562e5b0a626fe1dc answers_sha256=17c4625e0dd165963be85d26e9f6e5c93362a2c2e384e0a72194e7978d0ac4ba unknown_commands=0
2026-12-03 08:56:08 UTC  DONE  all conditions hold
2026-12-03 09:04:45 UTC  APPLY  places=19 changed=6 page_sha256=cfb2dbb532b0ca35e53fb64cc19856fad9885adc98a121de562e5b0a626fe1dc answers_sha256=1f3d5b6a8e2f8f0ce8c8d105fcc4ba48654deef0fd669bf3a7e2a3285be6feef unknown_commands=0
2026-12-03 09:04:45 UTC  DONE  all conditions hold
2026-12-03 09:05:24 UTC  DONE  all conditions hold
```

# How the run worked: Q157x4_66_157-4_332

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_66_157-4_332

Page: cote 157-4, scan 332. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:51:50 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=20
2026-12-03 15:53:23 UTC  CROP  P01 P01_c01.jpg scan_box=1229,180,1422,267 size=700x316
2026-12-03 15:53:24 UTC  CROP  P03 P03_c01.jpg scan_box=251,920,350,1015 size=700x672
2026-12-03 15:53:24 UTC  CROP  P04 P04_c01.jpg scan_box=261,1086,734,1212 size=700x186
2026-12-03 15:53:24 UTC  CROP  P10 P10_c01.jpg scan_box=591,1797,949,1904 size=700x209
2026-12-03 15:53:24 UTC  CROP  P11 P11_c01.jpg scan_box=585,1909,766,2027 size=700x456
2026-12-03 15:53:25 UTC  CROP  P12 P12_c01.jpg scan_box=1295,1950,1554,2103 size=700x414
2026-12-03 15:53:25 UTC  CROP  P13 P13_c01.jpg scan_box=308,2079,652,2207 size=700x260
2026-12-03 15:53:25 UTC  CROP  P15 P15_c01.jpg scan_box=316,2196,621,2299 size=700x236
2026-12-03 15:53:25 UTC  CROP  P16 P16_c01.jpg scan_box=613,2145,872,2256 size=700x300
2026-12-03 15:53:26 UTC  CROP  P17 P17_c01.jpg scan_box=1170,2160,1379,2274 size=700x382
2026-12-03 15:53:26 UTC  CROP  P18 P18_c01.jpg scan_box=318,2270,505,2342 size=700x270
2026-12-03 15:53:26 UTC  CROP  P20 P20_c01.jpg scan_box=1487,2248,1666,2335 size=700x340 on=G03
2026-12-03 15:53:26 UTC  CROP  P21 P21_c01.jpg scan_box=49,2091,368,2337 size=700x540 on=G04
2026-12-03 15:53:26 UTC  CROP  P21 P21_c02.jpg scan_box=322,1985,658,2237 size=700x525 on=G04
2026-12-03 15:54:56 UTC  CROP  X01 X01_c01.jpg scan_box=669,283,819,365 size=700x383 on=G01
2026-12-03 15:56:54 UTC  READINGS  places=13 letters=13 seen_sha256=37ef9090fad94f185ca45ee7e082c31c465bfbfc2061897f1e2b65dfb72f9376
2026-12-03 15:58:47 UTC  CROP  X02 X02_c01.jpg scan_box=751,983,902,1064 size=700x375 on=G02
2026-12-03 16:00:25 UTC  APPLY  places=13 changed=14 page_sha256=b69d6271eb19b0326cfe34c8f863a4a3d3ec04723283de5c4ba18f4e2525d9e9 answers_sha256=26ac3bfa131cad7c454aa3633640e1ab7402ce79c877bff1281342b85a84d3c7 unknown_commands=0
2026-12-03 16:00:25 UTC  DONE  all conditions hold
```

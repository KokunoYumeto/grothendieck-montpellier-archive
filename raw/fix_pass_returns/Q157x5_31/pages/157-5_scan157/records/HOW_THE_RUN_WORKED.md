# How the run worked: Q157x5_31_157-5_157

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_31_157-5_157

Page: cote 157-5, scan 157. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:14:08 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=19
2026-12-03 20:14:17 UTC  CROP  P02 P02_c01.jpg scan_box=211,482,548,577 size=700x197
2026-12-03 20:14:17 UTC  CROP  P15 P15_c01.jpg scan_box=1377,1824,1670,2031 size=700x495
2026-12-03 20:14:17 UTC  CROP  P15 P15_c02.jpg scan_box=257,2041,545,2191 size=700x365
2026-12-03 20:14:17 UTC  CROP  P16 P16_c01.jpg scan_box=480,2013,727,2184 size=700x485
2026-12-03 20:14:18 UTC  CROP  P17 P17_c01.jpg scan_box=1416,1964,1645,2073 size=700x333
2026-12-03 20:14:18 UTC  CROP  P18 P18_c01.jpg scan_box=274,2184,722,2330 size=700x228
2026-12-03 20:14:18 UTC  CROP  P19 P19_c01.jpg scan_box=839,2163,1187,2284 size=700x243
2026-12-03 20:14:18 UTC  CROP  P20 P20_c01.jpg scan_box=1118,2167,1660,2298 size=700x169
2026-12-03 20:14:18 UTC  CROP  P06 P06_c01.jpg scan_box=445,900,723,1032 size=700x332 on=G02
2026-12-03 20:14:32 UTC  READINGS  places=7 letters=7 seen_sha256=67be2193aa1796534977fd1daa7690b260b91becbee17cbb8fc15662673b31da
2026-12-03 20:14:48 UTC  CROP  P01 P01_c01.jpg scan_box=923,203,1297,287 size=700x157
2026-12-03 20:14:48 UTC  CROP  P05 P05_c01.jpg scan_box=828,729,1189,855 size=700x244
2026-12-03 20:14:59 UTC  CROP  X01 X01_c01.jpg scan_box=1028,199,1252,282 size=700x259 on=G01
2026-12-03 20:14:59 UTC  CROP  X02 X02_c01.jpg scan_box=904,2178,1170,2286 size=700x284 on=G03
2026-12-03 20:15:34 UTC  APPLY  places=7 changed=7 page_sha256=39220e5a45f445737170245edf1307f58cbeb13c7f7da3dcbf4a8b548cf22236 answers_sha256=944dacaebae33cdc847556a81ceef4b9ee4b26bb30d49c561d8ec7af11cd9dd7 unknown_commands=0
2026-12-03 20:15:34 UTC  DONE  all conditions hold
2026-12-03 20:18:30 UTC  DONE  all conditions hold
```

# How the run worked: FIXA60_83_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA60_83_023

Page: cote 83, scan 23. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 3 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:14:10 UTC  PLACES  places=7 pictures=2 his=0 placed_by_map=3
2026-12-01 15:15:09 UTC  CROP  P01 P01_c01.jpg scan_box=605,34,941,147 size=700x235
2026-12-01 15:15:13 UTC  CROP  P01 P01_c02.jpg scan_box=959,36,1193,143 size=700x320
2026-12-01 15:15:16 UTC  CROP  P02 P02_c01.jpg scan_box=633,144,802,247 size=700x427
2026-12-01 15:15:18 UTC  CROP  P02 P02_c02.jpg scan_box=817,142,1040,258 size=700x364
2026-12-01 15:15:33 UTC  CROP  P03 P03_c01.jpg scan_box=761,2053,1127,2234 size=700x346 on=G02
2026-12-01 15:15:40 UTC  CROP  P03 P03_c02.jpg scan_box=28,2069,717,2227 size=700x161 on=G02
2026-12-01 15:15:44 UTC  CROP  P03 P03_c03.jpg scan_box=406,1914,1211,1992 size=700x68 on=G02
2026-12-01 15:15:48 UTC  CROP  P03 P03_c04.jpg scan_box=28,1812,1216,1908 size=700x57 on=G02
2026-12-01 15:15:50 UTC  CROP  P03 P03_c05.jpg scan_box=173,1739,1196,1830 size=700x62 on=G02
2026-12-01 15:15:51 UTC  CROP  P03 P03_c06.jpg scan_box=792,1384,1615,1562 size=700x151 on=G02
2026-12-01 15:15:53 UTC  CROP  P03 P03_c07.jpg scan_box=401,1251,1331,1418 size=700x126 on=G02
2026-12-01 15:15:56 UTC  CROP  P03 P03_c08.jpg scan_box=776,1042,1138,1165 size=700x238 on=G02
2026-12-01 15:15:59 UTC  CROP  P03 P03_c09.jpg scan_box=425,801,1001,1003 size=700x245 on=G02
2026-12-01 15:16:02 UTC  CROP  P03 P03_c10.jpg scan_box=754,426,1220,637 size=700x317 on=G02
2026-12-01 15:16:04 UTC  CROP  P03 P03_c11.jpg scan_box=135,326,601,593 size=700x401 on=G02
2026-12-01 15:16:05 UTC  CROP  P04 P04_c01.jpg scan_box=1546,1255,1653,1637 size=196x700 on=G02
2026-12-01 15:16:06 UTC  CROP  P05 P05_c01.jpg scan_box=126,1430,444,1608 size=700x392 on=G02
2026-12-01 15:16:07 UTC  CROP  P06 P06_c01.jpg scan_box=137,1206,464,1444 size=700x509 on=G02
2026-12-01 15:16:08 UTC  CROP  P07 P07_c01.jpg scan_box=1189,220,1586,448 size=700x402 on=G02
2026-12-01 15:17:27 UTC  READINGS  places=7 letters=9 seen_sha256=b359aedcff3dcdc5c87935c7dd0acc6bc4e48285bd5ce5e0c2262df07b80485f
2026-12-01 15:18:06 UTC  CROP  P04 P04_c02.jpg scan_box=1550,1650,1660,1821 size=450x700 on=G02
2026-12-01 15:18:07 UTC  CROP  P05 P05_c02.jpg scan_box=1553,1280,1662,1637 size=214x700 on=G02
2026-12-01 15:18:07 UTC  CROP-REFUSED  P06 used=21 cap=21
2026-12-01 15:18:07 UTC  CROP-REFUSED  P07 used=21 cap=21
2026-12-01 15:18:08 UTC  CROP-REFUSED  P03 used=21 cap=21
2026-12-01 15:19:48 UTC  APPLY  places=7 changed=6 page_sha256=df1653934c03dcd114909f50dd1ea21b0b009fb9d1cc5132b06809d1738f06b3 answers_sha256=3046a59b6bccd6ab4d88ba89ab6bd2aaa4df4c1bbc98510bd8f763841f6287d7 unknown_commands=0
2026-12-01 15:19:48 UTC  DONE  all conditions hold
2026-12-01 15:41:08 UTC  DONE  all conditions hold
2026-12-01 15:43:18 UTC  DONE  all conditions hold
```

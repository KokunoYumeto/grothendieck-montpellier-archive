# How the run worked: FIXA79_77_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA79_77_045

Page: cote 77, scan 45. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 22 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| PLAIN | 3 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 22 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:57:54 UTC  PLACES  places=28 pictures=3 his=0 placed_by_map=0
2026-12-01 10:59:29 UTC  CROP  P02 P02_c01.jpg scan_box=694,61,762,145 size=567x700
2026-12-01 10:59:31 UTC  CROP  P04 P04_c01.jpg scan_box=839,205,919,282 size=700x674
2026-12-01 10:59:32 UTC  CROP  P05 P05_c01.jpg scan_box=962,153,1093,263 size=700x588
2026-12-01 10:59:36 UTC  CROP  P06 P06_c01.jpg scan_box=1150,202,1225,314 size=469x700
2026-12-01 10:59:39 UTC  CROP  P08 P08_c01.jpg scan_box=526,295,753,383 size=700x271
2026-12-01 10:59:43 UTC  CROP  P11 P11_c01.jpg scan_box=621,467,1244,619 size=700x171
2026-12-01 10:59:45 UTC  CROP  P13 P13_c01.jpg scan_box=588,619,726,701 size=700x416
2026-12-01 10:59:48 UTC  CROP  P15 P15_c01.jpg scan_box=915,753,995,847 size=596x700 on=G02
2026-12-01 10:59:56 UTC  CROP  P16 P16_c01.jpg scan_box=549,866,765,950 size=700x272
2026-12-01 10:59:59 UTC  CROP  P16 P16_c02.jpg scan_box=586,949,865,1042 size=700x233
2026-12-01 11:00:01 UTC  CROP  P16 P16_c03.jpg scan_box=1047,906,1168,1006 size=700x579
2026-12-01 11:00:04 UTC  CROP  P17 P17_c01.jpg scan_box=377,1053,749,1144 size=700x171
2026-12-01 11:00:09 UTC  CROP  P17 P17_c02.jpg scan_box=374,1129,975,1237 size=700x126
2026-12-01 11:00:11 UTC  CROP  P18 P18_c01.jpg scan_box=1100,1256,1313,1353 size=700x319
2026-12-01 11:00:16 UTC  CROP  P19 P19_c01.jpg scan_box=1043,1466,1172,1621 size=583x700
2026-12-01 11:00:20 UTC  CROP  P20 P20_c01.jpg scan_box=260,1625,419,1711 size=700x379
2026-12-01 11:00:24 UTC  CROP  P23 P23_c01.jpg scan_box=854,1697,925,1762 size=700x641
2026-12-01 11:00:30 UTC  CROP  P24 P24_c01.jpg scan_box=259,1849,399,1945 size=700x480
2026-12-01 11:00:37 UTC  CROP  P26 P26_c01.jpg scan_box=932,1819,1016,1895 size=700x633
2026-12-01 11:00:41 UTC  CROP  P27 P27_c01.jpg scan_box=1435,1795,1520,1891 size=620x700
2026-12-01 11:00:48 UTC  CROP  P28 P28_c01.jpg scan_box=530,1917,746,2030 size=700x366
2026-12-01 11:00:52 UTC  CROP  P28 P28_c02.jpg scan_box=726,1894,913,1986 size=700x344
2026-12-01 11:02:33 UTC  READINGS  places=28 letters=51 seen_sha256=34fac8374ba50d1c8c7987bab03f39ffea7cf0fc8b46aa4bee3ffcd6201d2fef
2026-12-01 11:04:13 UTC  CROP  P16 P16_c04.jpg scan_box=1315,924,1405,1015 size=692x700
2026-12-01 11:04:13 UTC  CROP  P16 P16_c05.jpg scan_box=1207,1063,1338,1155 size=700x492
2026-12-01 11:04:14 UTC  CROP  P11 P11_c02.jpg scan_box=569,445,1481,526 size=700x62
2026-12-01 11:04:14 UTC  CROP  P11 P11_c03.jpg scan_box=633,506,1135,627 size=700x169
2026-12-01 11:04:14 UTC  CROP  P17 P17_c03.jpg scan_box=234,1129,541,1238 size=700x249
2026-12-01 11:04:15 UTC  CROP  P28 P28_c03.jpg scan_box=571,1932,685,2003 size=700x436
2026-12-01 11:06:46 UTC  APPLY  places=28 changed=5 page_sha256=cbec64cdd80887e78c347cad5697c439b360cd51c737c83dbb0a112cdc04d879 answers_sha256=c010d140e3d6ec3b656fedc93dd8f19a8a8bbff11b0d3ff69d30f7fb78b003d5 unknown_commands=0
2026-12-01 11:07:12 UTC  DONE  all conditions hold
2026-12-01 11:08:30 UTC  APPLY  places=28 changed=5 page_sha256=6d2576ac9f5e49b60e165c72d58bc1a6f87711f8962a33cc59b155bc840f2fbc answers_sha256=c2b7e6c065e1343869c27bf5d15f7cbd2fd74c5873d5f2a4cb92c0504427c724 unknown_commands=0
2026-12-01 11:08:30 UTC  DONE  all conditions hold
2026-12-01 15:43:01 UTC  DONE  all conditions hold
```

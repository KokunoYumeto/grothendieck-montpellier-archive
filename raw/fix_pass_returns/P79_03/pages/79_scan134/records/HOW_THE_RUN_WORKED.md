# How the run worked: P79_03_79_134

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_03_79_134

Page: cote 79, scan 134. Written by tools/done.py from out/progress.log, 2026-12-01 18:44:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 8 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 4.

## The log

```
2026-12-01 18:40:16 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=19
2026-12-01 18:41:14 UTC  CROP  P01 P01_c01.jpg scan_box=476,63,650,129 size=700x266
2026-12-01 18:41:15 UTC  CROP  P02 P02_c01.jpg scan_box=1006,102,1104,179 size=700x550
2026-12-01 18:41:16 UTC  CROP  P03 P03_c01.jpg scan_box=825,233,1230,327 size=700x162
2026-12-01 18:41:17 UTC  CROP  P04 P04_c01.jpg scan_box=338,330,433,425 size=700x700
2026-12-01 18:41:18 UTC  CROP  P05 P05_c01.jpg scan_box=1353,325,1589,414 size=700x264
2026-12-01 18:41:19 UTC  CROP  P09 P09_c01.jpg scan_box=313,1042,462,1129 size=700x409
2026-12-01 18:41:20 UTC  CROP  P11 P11_c01.jpg scan_box=529,1410,839,1527 size=700x264
2026-12-01 18:41:22 UTC  CROP  P12 P12_c01.jpg scan_box=1126,1362,1642,1479 size=700x159
2026-12-01 18:41:23 UTC  CROP  P13 P13_c01.jpg scan_box=744,1632,1035,1714 size=700x197
2026-12-01 18:41:24 UTC  CROP  P15 P15_c01.jpg scan_box=1513,1578,1665,1678 size=700x461
2026-12-01 18:41:25 UTC  CROP  P16 P16_c01.jpg scan_box=1299,1694,1578,1765 size=700x178
2026-12-01 18:41:26 UTC  CROP  P17 P17_c01.jpg scan_box=291,2158,590,2249 size=700x213
2026-12-01 18:41:27 UTC  CROP  P17 P17_c02.jpg scan_box=1113,2022,1293,2105 size=700x323
2026-12-01 18:41:28 UTC  CROP  P18 P18_c01.jpg scan_box=325,2231,435,2313 size=700x522
2026-12-01 18:41:29 UTC  CROP  P19 P19_c01.jpg scan_box=1066,2258,1259,2335 size=700x279
2026-12-01 18:41:31 UTC  CROP  P20 P20_c01.jpg scan_box=15,35,663,519 size=700x523 on=page.jpg
2026-12-01 18:42:09 UTC  CROP  P05 P05_c02.jpg scan_box=1445,340,1585,403 size=700x315
2026-12-01 18:42:09 UTC  CROP  P19 P19_c02.jpg scan_box=1208,2251,1383,2338 size=700x348
2026-12-01 18:42:10 UTC  CROP  P20 P20_c02.jpg scan_box=299,51,583,252 size=700x495 on=page.jpg
2026-12-01 18:42:46 UTC  READINGS  places=17 letters=34 seen_sha256=cbf016c58333e161d4a7c5731ad3e07bafe9ddf542e17878f10cfe45a5937f56
2026-12-01 18:44:23 UTC  APPLY  places=17 changed=6 page_sha256=3109a602886634e938eae8f2523c2cd4bd658947cfafc3bbe198afcee718bbb3 answers_sha256=d542c47439a3541144204798d58ea71922385a7f0b2173ea0cea34375ed3c50e unknown_commands=0
2026-12-01 18:44:23 UTC  DONE  all conditions hold
```

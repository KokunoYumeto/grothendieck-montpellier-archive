# How the run worked: N34_01_34_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_01_34_020

Page: cote 34, scan 20. Written by tools/done.py from out/progress.log, 2026-12-01 18:08:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 17:46:24 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=8
2026-12-01 17:47:16 UTC  CROP  P01 P01_c01.jpg scan_box=1137,122,1239,195 size=700x501
2026-12-01 17:47:16 UTC  CROP  P04 P04_c01.jpg scan_box=1445,214,1520,278 size=700x597
2026-12-01 17:47:17 UTC  CROP  P05 P05_c01.jpg scan_box=581,410,973,486 size=700x136
2026-12-01 17:47:17 UTC  CROP  P05 P05_c02.jpg scan_box=967,404,1361,481 size=700x137
2026-12-01 17:47:18 UTC  CROP  P12 P12_c01.jpg scan_box=519,822,888,916 size=700x178
2026-12-01 17:47:18 UTC  CROP  P15 P15_c01.jpg scan_box=470,1562,970,1657 size=700x133
2026-12-01 17:47:18 UTC  CROP  P15 P15_c02.jpg scan_box=970,1552,1292,1642 size=700x196
2026-12-01 17:47:19 UTC  CROP  P16 P16_c01.jpg scan_box=631,1734,914,1834 size=700x247
2026-12-01 17:47:19 UTC  CROP  P16 P16_c02.jpg scan_box=911,1728,1243,1879 size=700x318
2026-12-01 17:47:19 UTC  CROP  P21 P21_c01.jpg scan_box=370,2090,675,2141 size=700x117
2026-12-01 17:47:20 UTC  CROP  P22 P22_c01.jpg scan_box=1452,2080,1646,2129 size=700x177
2026-12-01 17:48:02 UTC  READINGS  places=8 letters=14 seen_sha256=b26d16b7eafef4ef34678b2f1943b8b2316a4c5a032e1fe7e01f3624c9810fdc
2026-12-01 17:48:22 UTC  CROP  P22 P22_c02.jpg scan_box=1459,2080,1534,2128 size=700x448
2026-12-01 17:49:09 UTC  APPLY  places=8 changed=5 page_sha256=7c4002722354f165f35a7a9863a51a740b41992c460a1dc3e4efa742a8511eb8 answers_sha256=263f4172f571160fab82101202a1021bc7856a9bee79fd6f4cae01dc7bb01544 unknown_commands=0
2026-12-01 17:49:10 UTC  DONE  all conditions hold
2026-12-01 18:08:02 UTC  DONE  all conditions hold
```

# How the run worked: Q157x5_19_157-5_097

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_19_157-5_097

Page: cote 157-5, scan 97. Written by tools/done.py from out/progress.log, 2026-12-03 15:49:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:40:19 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=24
2026-12-03 15:41:43 UTC  CROP  P01 P01_c01.jpg scan_box=651,115,938,191 size=700x185
2026-12-03 15:41:43 UTC  CROP  P04 P04_c01.jpg scan_box=739,954,994,1042 size=700x242
2026-12-03 15:41:43 UTC  CROP  P05 P05_c01.jpg scan_box=237,1091,633,1203 size=700x198
2026-12-03 15:41:44 UTC  CROP  P06 P06_c01.jpg scan_box=919,990,1509,1091 size=700x120
2026-12-03 15:41:44 UTC  CROP  P11 P11_c01.jpg scan_box=968,1419,1401,1536 size=700x189
2026-12-03 15:41:44 UTC  CROP  P12 P12_c01.jpg scan_box=1444,1423,1629,1507 size=700x318
2026-12-03 15:41:45 UTC  CROP  P13 P13_c01.jpg scan_box=1346,1473,1519,1577 size=700x421
2026-12-03 15:41:45 UTC  CROP  P17 P17_c01.jpg scan_box=469,1768,1020,1924 size=700x198
2026-12-03 15:41:45 UTC  CROP  P19 P19_c01.jpg scan_box=907,1795,1470,1939 size=700x179
2026-12-03 15:41:45 UTC  CROP  P20 P20_c01.jpg scan_box=526,2031,1167,2160 size=700x141
2026-12-03 15:41:46 UTC  CROP  P22 P22_c01.jpg scan_box=731,2103,951,2211 size=700x344
2026-12-03 15:41:46 UTC  CROP  P23 P23_c01.jpg scan_box=1222,2093,1401,2171 size=700x305
2026-12-03 15:41:46 UTC  CROP  P24 P24_c01.jpg scan_box=493,2205,896,2329 size=700x215
2026-12-03 15:41:46 UTC  CROP  X01 X01_c01.jpg scan_box=636,1660,1379,1797 size=700x129 on=G04
2026-12-03 15:43:22 UTC  CROP  P11 P11_c02.jpg scan_box=1222,1261,1662,1399 size=700x220
2026-12-03 15:43:59 UTC  READINGS  places=13 letters=13 seen_sha256=df92b018457d133abbf5ec27df26e3087408f0843206bfd96b5312e04ff8e5fb
2026-12-03 15:46:16 UTC  CROP  X02 X02_c01.jpg scan_box=682,1555,817,1621 size=700x342 on=G04
2026-12-03 15:46:16 UTC  CROP  X03 X03_c01.jpg scan_box=417,1608,657,1705 size=700x283 on=G04
2026-12-03 15:46:16 UTC  CROP  P25 P25_c01.jpg scan_box=9,1484,259,1861 size=464x700 on=G04
2026-12-03 15:46:17 UTC  CROP  P26 P26_c01.jpg scan_box=16,2031,281,2298 size=695x700 on=G04
2026-12-03 15:48:20 UTC  CROP  P15 P15_c01.jpg scan_box=1259,1541,1669,1657 size=700x198 on=G04
2026-12-03 15:49:35 UTC  APPLY  places=13 changed=9 page_sha256=df9a3ff6f02fe6c2accd3e2b068167efb7c4ff106783c6a35b14986ab7be53e5 answers_sha256=a4b46e3d6f3fe34498a63ca4aa08dfd9b71a47f0c2fe44f490f32fd689c417e1 unknown_commands=0
2026-12-03 15:49:35 UTC  DONE  all conditions hold
```

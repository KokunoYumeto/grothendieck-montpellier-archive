# How the run worked: Q157x4_62_157-4_311

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_62_157-4_311

Page: cote 157-4, scan 311. Written by tools/done.py from out/progress.log, 2026-12-03 17:08:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:04:01 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=21
2026-12-03 17:04:50 UTC  CROP  P01 P01_c01.jpg scan_box=794,93,1044,191 size=700x274
2026-12-03 17:04:51 UTC  CROP  P03 P03_c01.jpg scan_box=1274,256,1535,345 size=700x239
2026-12-03 17:04:51 UTC  CROP  P04 P04_c01.jpg scan_box=1341,354,1413,409 size=700x535
2026-12-03 17:04:51 UTC  CROP  P07 P07_c01.jpg scan_box=386,1006,735,1125 size=700x239
2026-12-03 17:04:52 UTC  CROP  P09 P09_c01.jpg scan_box=373,1128,671,1231 size=700x242
2026-12-03 17:04:52 UTC  CROP  P12 P12_c01.jpg scan_box=265,1820,450,1924 size=700x394
2026-12-03 17:04:53 UTC  CROP  P13 P13_c01.jpg scan_box=1075,1728,1234,1832 size=700x458
2026-12-03 17:04:53 UTC  CROP  P20 P20_c01.jpg scan_box=417,2257,517,2337 size=700x560
2026-12-03 17:06:13 UTC  READINGS  places=8 letters=8 seen_sha256=6bb6892363594cd32e07b828b72e9b4fd802070a0d57d321a224bee792b4a91c
2026-12-03 17:07:38 UTC  CROP  X01 X01_c01.jpg scan_box=232,628,343,691 size=700x397 on=G01
2026-12-03 17:07:38 UTC  CROP  P03 P03_c02.jpg scan_box=1171,1839,1270,1930 size=700x643 on=G03
2026-12-03 17:08:28 UTC  APPLY  places=8 changed=7 page_sha256=da65e6ebfadf4e89f21b29f0e9b2887b23f9b6b3bf29253a10205729feefb1d1 answers_sha256=fbcb89b48eaf1d6144a5201e6103e587ab7c719aa8ded6cbad0bf666204c7261 unknown_commands=0
2026-12-03 17:08:28 UTC  DONE  all conditions hold
```

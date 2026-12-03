# How the run worked: Q156x9_05_156-9_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_05_156-9_023

Page: cote 156-9, scan 23. Written by tools/done.py from out/progress.log, 2026-12-03 15:19:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 5 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:17:09 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=16
2026-12-03 15:17:40 UTC  CROP  P03 P03_c01.jpg scan_box=1313,314,1635,421 size=700x233
2026-12-03 15:17:40 UTC  CROP  P04 P04_c01.jpg scan_box=1430,435,1556,498 size=700x350
2026-12-03 15:17:41 UTC  CROP  P05 P05_c01.jpg scan_box=907,526,1163,665 size=700x380
2026-12-03 15:17:41 UTC  CROP  P06 P06_c01.jpg scan_box=1216,629,1638,757 size=700x212
2026-12-03 15:17:41 UTC  CROP  P09 P09_c01.jpg scan_box=1272,1018,1426,1101 size=700x377
2026-12-03 15:17:41 UTC  CROP  P11 P11_c01.jpg scan_box=1505,1195,1566,1279 size=508x700
2026-12-03 15:17:41 UTC  CROP  P12 P12_c01.jpg scan_box=659,1299,1000,1423 size=700x255
2026-12-03 15:17:42 UTC  CROP  P14 P14_c01.jpg scan_box=960,1652,1115,1750 size=700x443
2026-12-03 15:17:42 UTC  CROP  P14 P14_c02.jpg scan_box=479,1694,841,1857 size=700x315
2026-12-03 15:17:42 UTC  CROP  P16 P16_c01.jpg scan_box=1293,2234,1607,2316 size=700x183
2026-12-03 15:17:42 UTC  CROP  P01 P01_c01.jpg scan_box=453,96,610,194 size=700x437 on=G01
2026-12-03 15:18:03 UTC  READINGS  places=9 letters=16 seen_sha256=25ed34c2bbbc516ed8309b60ad6debda21d205f867ec1291a9b1ffadd68c2e0d
2026-12-03 15:19:36 UTC  APPLY  places=9 changed=7 page_sha256=b6d4f29e8748bc61c427805a2cf8d7429f7e598f0c651e95e6dfa80f20f73184 answers_sha256=68c7a4bd1602346c11319e6ef1afc47eed3a00f9821aae09f72f800fabadaad9 unknown_commands=0
2026-12-03 15:19:36 UTC  DONE  all conditions hold
```

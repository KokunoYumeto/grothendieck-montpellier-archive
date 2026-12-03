# How the run worked: Q157x5_62_157-5_311

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_62_157-5_311

Page: cote 157-5, scan 311. Written by tools/done.py from out/progress.log, 2026-12-03 15:26:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:20:39 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=20
2026-12-03 15:21:49 UTC  CROP  P01 P01_c01.jpg scan_box=706,19,834,100 size=700x443 on=page.jpg
2026-12-03 15:21:49 UTC  CROP  P02 P02_c01.jpg scan_box=515,94,780,202 size=700x285
2026-12-03 15:21:49 UTC  CROP  P02 P02_c02.jpg scan_box=876,209,1250,330 size=700x226
2026-12-03 15:21:50 UTC  CROP  P05 P05_c01.jpg scan_box=308,730,829,820 size=700x121
2026-12-03 15:21:50 UTC  CROP  P06 P06_c01.jpg scan_box=1267,826,1594,905 size=700x169
2026-12-03 15:21:50 UTC  CROP  P07 P07_c01.jpg scan_box=445,982,620,1068 size=700x344
2026-12-03 15:21:50 UTC  CROP  P08 P08_c01.jpg scan_box=659,938,967,1034 size=700x218
2026-12-03 15:21:50 UTC  CROP  P10 P10_c01.jpg scan_box=1425,1187,1665,1314 size=700x370
2026-12-03 15:21:51 UTC  CROP  P10 P10_c02.jpg scan_box=1568,1240,1684,1368 size=634x700 on=page.jpg
2026-12-03 15:21:51 UTC  CROP  P11 P11_c01.jpg scan_box=275,1498,673,1595 size=700x171
2026-12-03 15:21:51 UTC  CROP  P12 P12_c01.jpg scan_box=845,1440,1013,1524 size=700x350
2026-12-03 15:21:52 UTC  CROP  P14 P14_c01.jpg scan_box=765,1688,1554,1814 size=700x112
2026-12-03 15:21:52 UTC  CROP  P19 P19_c01.jpg scan_box=913,2145,1143,2233 size=700x268
2026-12-03 15:23:17 UTC  READINGS  places=11 letters=11 seen_sha256=400a22953585ada5cb179b8ae5545d31445d8f58c884aaa63ff2bb87173e32b3
2026-12-03 15:24:27 UTC  CROP  P14 P14_c02.jpg scan_box=260,1888,558,1996 size=700x254
2026-12-03 15:24:27 UTC  CROP  X01 X01_c01.jpg scan_box=1239,442,1530,545 size=700x248 on=G01
2026-12-03 15:26:14 UTC  APPLY  places=11 changed=11 page_sha256=579fc81ab544e36649493498a9fc99a20c2b8fcc6ca9c4409eef23731fe04ce4 answers_sha256=83b199e1e4ca5313a13c2db17a0a4a8329cb3ddaae500ba640b9250d2d5ce39a unknown_commands=0
2026-12-03 15:26:14 UTC  DONE  all conditions hold
```

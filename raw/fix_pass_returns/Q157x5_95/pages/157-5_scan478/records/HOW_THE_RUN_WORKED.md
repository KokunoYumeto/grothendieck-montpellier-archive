# How the run worked: Q157x5_95_157-5_478

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_95_157-5_478

Page: cote 157-5, scan 478. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:54:52 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=8
2026-12-03 15:55:33 UTC  CROP  P01 P01_c01.jpg scan_box=496,126,765,277 size=700x393
2026-12-03 15:55:33 UTC  CROP  P01 P01_c02.jpg scan_box=1074,125,1452,254 size=700x239
2026-12-03 15:55:33 UTC  CROP  P02 P02_c01.jpg scan_box=1388,290,1671,375 size=700x210
2026-12-03 15:55:33 UTC  CROP  P03 P03_c01.jpg scan_box=1324,353,1515,477 size=700x454
2026-12-03 15:55:33 UTC  CROP  P04 P04_c01.jpg scan_box=401,533,503,614 size=700x556
2026-12-03 15:55:34 UTC  CROP  P06 P06_c01.jpg scan_box=555,872,777,996 size=700x391
2026-12-03 15:55:34 UTC  CROP  P06 P06_c02.jpg scan_box=796,871,939,944 size=700x357
2026-12-03 15:55:34 UTC  CROP  P06 P06_c03.jpg scan_box=1095,870,1249,963 size=700x423
2026-12-03 15:55:34 UTC  CROP  P08 P08_c01.jpg scan_box=1195,1328,1455,1421 size=700x250
2026-12-03 15:56:30 UTC  READINGS  places=6 letters=6 seen_sha256=2760d3cd1bd1112678acabddc154e26b3a85483677d24e4a6c2cad6985c317a6
2026-12-03 15:57:46 UTC  CROP  P08 P08_c02.jpg scan_box=995,1378,1145,1469 size=700x425
2026-12-03 15:58:26 UTC  APPLY  places=6 changed=6 page_sha256=c7c61e7aa13d1df18ffafcb209dba16c2d5c1961aeb05823d3719f9f96b151b7 answers_sha256=9d1d7621764bb7e7e44e337941f2f3b8fc881576d75ae799dff69c959708ffe4 unknown_commands=0
2026-12-03 15:58:26 UTC  DONE  all conditions hold
```

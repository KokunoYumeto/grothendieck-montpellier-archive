# How the run worked: Q157x3_12_157-3_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_12_157-3_061

Page: cote 157-3, scan 61. Written by tools/done.py from out/progress.log, 2026-12-03 16:11:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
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
| INK | 1 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:00:36 UTC  PLACES  places=8 pictures=7 his=0 placed_by_map=22
2026-12-03 16:02:01 UTC  CROP  P02 P02_c01.jpg scan_box=1437,89,1640,166 size=700x266
2026-12-03 16:02:01 UTC  CROP  P07 P07_c01.jpg scan_box=864,701,942,762 size=700x547
2026-12-03 16:02:01 UTC  CROP  P11 P11_c01.jpg scan_box=889,884,1148,960 size=700x205
2026-12-03 16:02:01 UTC  CROP  P12 P12_c01.jpg scan_box=1253,1120,1540,1183 size=700x154
2026-12-03 16:02:01 UTC  CROP  P17 P17_c01.jpg scan_box=1198,1757,1278,1811 size=700x472
2026-12-03 16:02:02 UTC  CROP  P18 P18_c01.jpg scan_box=1393,1755,1658,1820 size=700x172
2026-12-03 16:02:02 UTC  CROP  P18 P18_c02.jpg scan_box=309,1885,424,1965 size=700x487
2026-12-03 16:02:02 UTC  CROP  P19 P19_c01.jpg scan_box=464,1858,684,1921 size=700x200
2026-12-03 16:02:02 UTC  CROP  P24 P24_c01.jpg scan_box=3,1171,307,1573 size=529x700 on=page.jpg
2026-12-03 16:03:50 UTC  CROP  P24 P24_c02.jpg scan_box=24,1355,112,1419 size=700x509 on=M01
2026-12-03 16:04:18 UTC  READINGS  places=8 letters=8 seen_sha256=df6ba5c75a9b92cc28219f76779c4a705469ab9d0395abbbb4cedcb033238bf1
2026-12-03 16:07:31 UTC  CROP  X01 X01_c01.jpg scan_box=396,97,463,157 size=700x627 on=G01
2026-12-03 16:09:15 UTC  CROP  X02 X02_c01.jpg scan_box=392,1153,564,1244 size=700x370 on=G04
2026-12-03 16:11:09 UTC  APPLY  places=8 changed=9 page_sha256=b3b686d59b72489acd839286de35bcc102d0b9340ae46cab88b150d870a1b225 answers_sha256=f7cba94de04a3cc988792021264a0853586303e7177b19e21b9321a24cc3b3e8 unknown_commands=0
2026-12-03 16:11:09 UTC  DONE  all conditions hold
2026-12-03 16:11:42 UTC  DONE  all conditions hold
```

# How the run worked: Q157x4_09_157-4_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_09_157-4_042

Page: cote 157-4, scan 42. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:58:37 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=18
2026-12-03 15:59:22 UTC  CROP  P02 P02_c01.jpg scan_box=219,294,645,422 size=700x210
2026-12-03 15:59:22 UTC  CROP  P03 P03_c01.jpg scan_box=231,508,307,580 size=700x663
2026-12-03 15:59:22 UTC  CROP  P05 P05_c01.jpg scan_box=1495,760,1663,842 size=700x342
2026-12-03 15:59:22 UTC  CROP  P06 P06_c01.jpg scan_box=819,908,1013,1043 size=700x487
2026-12-03 15:59:23 UTC  CROP  P06 P06_c02.jpg scan_box=1044,886,1337,999 size=700x270
2026-12-03 15:59:23 UTC  CROP  P06 P06_c03.jpg scan_box=240,946,373,1048 size=700x537
2026-12-03 15:59:23 UTC  CROP  P09 P09_c01.jpg scan_box=250,1506,361,1576 size=700x441
2026-12-03 15:59:23 UTC  CROP  P10 P10_c01.jpg scan_box=246,1682,393,1778 size=700x457
2026-12-03 15:59:23 UTC  CROP  P11 P11_c01.jpg scan_box=1218,1727,1531,1842 size=700x257
2026-12-03 15:59:24 UTC  CROP  P12 P12_c01.jpg scan_box=576,1907,682,1993 size=700x568
2026-12-03 15:59:24 UTC  CROP  P14 P14_c01.jpg scan_box=654,2125,827,2229 size=700x421
2026-12-03 15:59:24 UTC  CROP  P17 P17_c01.jpg scan_box=1433,2186,1558,2254 size=700x381
2026-12-03 16:00:07 UTC  CROP  P03 P03_c02.jpg scan_box=487,498,635,576 size=700x369
2026-12-03 16:00:50 UTC  READINGS  places=10 letters=10 seen_sha256=28df5275ca6bfdcb8ed11a23fec4be18b2c021b31ce85dfe38076c92053a2958
2026-12-03 16:02:33 UTC  CROP  X01 X01_c01.jpg scan_box=1101,1248,1213,1305 size=700x356 on=G03
2026-12-03 16:04:38 UTC  APPLY  places=10 changed=6 page_sha256=9f5662ee084328653b46517eb2e7e78d8356a0160697863410c6ef769b3c7a43 answers_sha256=56adfa2cb710341230712fb59c42f769d830a4a95a53fff283e0c834c6ee12d1 unknown_commands=0
2026-12-03 16:04:38 UTC  DONE  all conditions hold
```

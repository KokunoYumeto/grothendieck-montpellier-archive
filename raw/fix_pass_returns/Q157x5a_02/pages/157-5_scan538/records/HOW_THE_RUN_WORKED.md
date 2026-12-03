# How the run worked: Q157x5a_02_157-5_538

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_02_157-5_538

Page: cote 157-5, scan 538. Written by tools/done.py from out/progress.log, 2026-12-03 18:27:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:23:39 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=22
2026-12-03 18:24:31 UTC  CROP  P01 P01_c01.jpg scan_box=238,182,685,326 size=700x226
2026-12-03 18:24:31 UTC  CROP  P02 P02_c01.jpg scan_box=783,185,886,255 size=700x476
2026-12-03 18:24:31 UTC  CROP  P08 P08_c01.jpg scan_box=1411,893,1558,958 size=700x310
2026-12-03 18:24:31 UTC  CROP  P11 P11_c01.jpg scan_box=410,1152,829,1257 size=700x175
2026-12-03 18:24:31 UTC  CROP  P12 P12_c01.jpg scan_box=220,1264,386,1373 size=700x460
2026-12-03 18:24:32 UTC  CROP  P13 P13_c01.jpg scan_box=1232,1234,1578,1333 size=700x200
2026-12-03 18:24:32 UTC  CROP  P14 P14_c01.jpg scan_box=592,1421,1195,1538 size=700x136
2026-12-03 18:24:32 UTC  CROP  P17 P17_c01.jpg scan_box=1333,1750,1419,1855 size=573x700
2026-12-03 18:24:32 UTC  CROP  P18 P18_c01.jpg scan_box=243,1896,347,1991 size=700x639
2026-12-03 18:24:32 UTC  CROP  P18 P18_c02.jpg scan_box=506,1876,1010,1990 size=700x158
2026-12-03 18:24:32 UTC  CROP  P10 P10_c01.jpg scan_box=606,1017,1008,1132 size=700x200 on=G03
2026-12-03 18:24:33 UTC  CROP  X01 X01_c01.jpg scan_box=864,1562,1186,1766 size=700x443 on=G04
2026-12-03 18:25:26 UTC  READINGS  places=9 letters=9 seen_sha256=d09debfb890b7bd814ae5f143eb026e5d0b1c11244e46739384c3b974b18ebf5
2026-12-03 18:26:34 UTC  CROP  P16 P16_c01.jpg scan_box=665,1783,928,1873 size=700x240 on=G04
2026-12-03 18:27:31 UTC  APPLY  places=9 changed=9 page_sha256=3fff98f74391c66eee855c28a4ec79a142332efd08ff0af0710196d7d6b47650 answers_sha256=67e8015fdca5339173702989af0e82e746130eaacd5866f2d1e9b429a5554248 unknown_commands=0
2026-12-03 18:27:31 UTC  DONE  all conditions hold
```

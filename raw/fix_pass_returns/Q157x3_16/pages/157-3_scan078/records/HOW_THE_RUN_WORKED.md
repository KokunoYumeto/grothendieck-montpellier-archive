# How the run worked: Q157x3_16_157-3_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_16_157-3_078

Page: cote 157-3, scan 78. Written by tools/done.py from out/progress.log, 2026-12-03 18:24:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: P44 (none (G03 x0.69)).

## The log

```
2026-12-03 18:17:28 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=44
2026-12-03 18:18:40 UTC  CROP  P01 P01_c01.jpg scan_box=767,154,1255,239 size=700x122
2026-12-03 18:18:41 UTC  CROP  P02 P02_c01.jpg scan_box=959,195,1164,308 size=700x386
2026-12-03 18:18:41 UTC  CROP  P08 P08_c01.jpg scan_box=560,410,666,483 size=700x482
2026-12-03 18:18:41 UTC  CROP  P14 P14_c01.jpg scan_box=736,740,832,821 size=700x591
2026-12-03 18:18:41 UTC  CROP  P15 P15_c01.jpg scan_box=933,668,1315,784 size=700x213
2026-12-03 18:18:41 UTC  CROP  P29 P29_c01.jpg scan_box=1446,1455,1660,1539 size=700x275
2026-12-03 18:18:41 UTC  CROP  P32 P32_c01.jpg scan_box=1450,1603,1648,1710 size=700x378
2026-12-03 18:18:42 UTC  CROP  P34 P34_c01.jpg scan_box=1480,1758,1661,1842 size=700x325
2026-12-03 18:18:42 UTC  CROP  P41 P41_c01.jpg scan_box=1187,2073,1652,2199 size=700x190
2026-12-03 18:18:42 UTC  CROP  X01 X01_c01.jpg scan_box=1452,1256,1524,1334 size=646x700 on=G02
2026-12-03 18:18:42 UTC  CROP  X02 X02_c01.jpg scan_box=983,1394,1122,1491 size=700x488 on=G02
2026-12-03 18:18:42 UTC  CROP  X03 X03_c01.jpg scan_box=1220,1624,1317,1696 size=700x520 on=G02
2026-12-03 18:19:44 UTC  READINGS  places=10 letters=10 seen_sha256=13077c3e370b08320fd34fa71a129367750f721f109cec46e7b47d02040bcda0
2026-12-03 18:21:55 UTC  CROP  P18 P18_c01.jpg scan_box=1448,664,1655,781 size=700x396 on=G01
2026-12-03 18:23:58 UTC  APPLY  places=10 changed=9 page_sha256=5a62edfc6a50b8d78db2d948962c50cc8599fcf995daa9e86a8b58ac940238b4 answers_sha256=7a86873412948ff1d36c5c560524722a6e0ec727508100bfeba2b3713eb8cf3c unknown_commands=1
2026-12-03 18:23:58 UTC  DONE  all conditions hold
2026-12-03 18:24:40 UTC  APPLY  places=10 changed=9 page_sha256=cd8e0686c68546364db4230a477b0f7f5c75441bc95acd75a23c21c694bb4df5 answers_sha256=7a86873412948ff1d36c5c560524722a6e0ec727508100bfeba2b3713eb8cf3c unknown_commands=0
2026-12-03 18:24:40 UTC  DONE  all conditions hold
```

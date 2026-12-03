# How the run worked: Q157x2_10_157-2_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_10_157-2_052

Page: cote 157-2, scan 52. Written by tools/done.py from out/progress.log, 2026-12-03 17:20:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:13:31 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=18
2026-12-03 17:14:43 UTC  CROP  P01 P01_c01.jpg scan_box=441,19,634,122 size=700x374
2026-12-03 17:14:43 UTC  CROP  P02 P02_c01.jpg scan_box=856,275,1098,349 size=700x214
2026-12-03 17:14:43 UTC  CROP  P04 P04_c01.jpg scan_box=1335,557,1640,666 size=700x250
2026-12-03 17:14:43 UTC  CROP  P05 P05_c01.jpg scan_box=855,792,1055,885 size=700x326
2026-12-03 17:14:44 UTC  CROP  P07 P07_c01.jpg scan_box=773,956,1136,1080 size=700x239
2026-12-03 17:14:44 UTC  CROP  P08 P08_c01.jpg scan_box=797,1109,909,1181 size=700x450
2026-12-03 17:14:44 UTC  CROP  P10 P10_c01.jpg scan_box=1362,1315,1476,1391 size=700x467
2026-12-03 17:14:44 UTC  CROP  P18 P18_c01.jpg scan_box=539,2255,799,2338 size=700x223
2026-12-03 17:14:44 UTC  CROP  P14 P14_c01.jpg scan_box=956,1766,1266,1833 size=700x151
2026-12-03 17:15:56 UTC  READINGS  places=8 letters=8 seen_sha256=96d66f8a00a7ecf9bf2214c43549e03673267809a950d7a72b23d8e28106c3a2
2026-12-03 17:18:05 UTC  CROP  X02 X02_c01.jpg scan_box=261,1808,563,1896 size=700x204 on=G04
2026-12-03 17:18:05 UTC  CROP  X01 X01_c01.jpg scan_box=334,1140,410,1213 size=700x672 on=G03
2026-12-03 17:20:09 UTC  APPLY  places=8 changed=6 page_sha256=b3bb25d0c4fc4e64ad2177f580668b4085ff5abb81854d8fd1cddf4e800a3bff answers_sha256=3427b656d82ddc9f65100b74493642f6ae0307962418928ec34528cd885aaf52 unknown_commands=0
2026-12-03 17:20:09 UTC  DONE  all conditions hold
2026-12-03 17:20:46 UTC  DONE  all conditions hold
```

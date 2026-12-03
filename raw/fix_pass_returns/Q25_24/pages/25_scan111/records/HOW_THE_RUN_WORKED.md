# How the run worked: Q25_24_25_111

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_24_25_111

Page: cote 25, scan 111. Written by tools/done.py from out/progress.log, 2026-12-03 20:19:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| mine | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:12:40 UTC  PLACES  places=2 pictures=7 his=0 placed_by_map=17
2026-12-03 20:12:57 UTC  CROP  P10 P10_c01.jpg scan_box=1212,953,1363,1031 size=700x362
2026-12-03 20:12:57 UTC  CROP  P17 P17_c01.jpg scan_box=1427,2011,1589,2088 size=700x333
2026-12-03 20:12:57 UTC  CROP  P07 P07_c01.jpg scan_box=592,718,763,809 size=700x373
2026-12-03 20:12:57 UTC  CROP  P09 P09_c01.jpg scan_box=698,818,894,888 size=700x250
2026-12-03 20:13:08 UTC  READINGS  places=2 letters=2 seen_sha256=18f8529f3ea447635d4a5f52d569418ceac4384fc751f8478f1a13218ab4e770
2026-12-03 20:13:16 UTC  CROP  X01 X01_c01.jpg scan_box=504,820,626,892 size=700x413 on=G04
2026-12-03 20:13:17 UTC  CROP  X02 X02_c01.jpg scan_box=701,819,851,888 size=700x322 on=G04
2026-12-03 20:13:17 UTC  CROP  X03 X03_c01.jpg scan_box=423,1886,572,1957 size=700x334 on=G07
2026-12-03 20:13:17 UTC  CROP  X04 X04_c01.jpg scan_box=1478,1242,1652,1315 size=700x294 on=G05
2026-12-03 20:13:17 UTC  CROP  X05 X05_c01.jpg scan_box=178,1383,461,1440 size=700x141 on=G05
2026-12-03 20:13:28 UTC  CROP  P01 P01_c01.jpg scan_box=843,94,1325,174 size=700x116
2026-12-03 20:14:02 UTC  APPLY  places=2 changed=7 page_sha256=94d7a431c187efde9b5422bb8a94b31b7886cb49f6eb493e07cb7328a5cfeba2 answers_sha256=7c5dd3e25a8ed2b0c504d14bac7d492d2acdca40414ad4bbabecb4f92ad6ddc7 unknown_commands=0
2026-12-03 20:14:02 UTC  DONE  all conditions hold
2026-12-03 20:19:19 UTC  DONE  all conditions hold
```

# How the run worked: Q157x1_46_157-1_231

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_46_157-1_231

Page: cote 157-1, scan 231. Written by tools/done.py from out/progress.log, 2026-12-03 15:56:38 UTC.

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
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:51:36 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=17
2026-12-03 15:52:25 UTC  CROP  P06 P06_c01.jpg scan_box=1478,655,1650,779 size=700x505
2026-12-03 15:52:25 UTC  CROP  P07 P07_c01.jpg scan_box=248,918,345,1020 size=666x700
2026-12-03 15:52:25 UTC  CROP  P08 P08_c01.jpg scan_box=458,1170,576,1274 size=700x617
2026-12-03 15:52:25 UTC  CROP  P09 P09_c01.jpg scan_box=660,1431,796,1538 size=700x551
2026-12-03 15:52:25 UTC  CROP  P10 P10_c01.jpg scan_box=929,1383,1650,1509 size=700x122
2026-12-03 15:52:26 UTC  CROP  P12 P12_c01.jpg scan_box=241,1589,666,1716 size=700x209
2026-12-03 15:52:26 UTC  CROP  P15 P15_c01.jpg scan_box=250,1853,519,1979 size=700x328
2026-12-03 15:52:26 UTC  CROP  P16 P16_c01.jpg scan_box=754,1918,1045,2052 size=700x322
2026-12-03 15:53:35 UTC  READINGS  places=8 letters=8 seen_sha256=cff57dba2d6a0f3f758e534e1f871d6a40d29b357795752c4719fc8dff894d25
2026-12-03 15:54:41 UTC  CROP  P15 P15_c02.jpg scan_box=250,1889,509,2008 size=700x322
2026-12-03 15:54:42 UTC  CROP  X01 X01_c01.jpg scan_box=962,953,1472,1036 size=700x114 on=G02
2026-12-03 15:56:37 UTC  APPLY  places=8 changed=7 page_sha256=62a672642fcdaf6b827bfb0592457c230d5ce3d579db281aaada7949b46f1505 answers_sha256=fe22226079151ac5e3d78c94dd57b56f910afa1cb81dacb80179b9be7d8cda9b unknown_commands=0
2026-12-03 15:56:38 UTC  DONE  all conditions hold
```

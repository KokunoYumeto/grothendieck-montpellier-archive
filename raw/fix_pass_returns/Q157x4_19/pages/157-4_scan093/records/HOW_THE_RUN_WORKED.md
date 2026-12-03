# How the run worked: Q157x4_19_157-4_093

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_19_157-4_093

Page: cote 157-4, scan 93. Written by tools/done.py from out/progress.log, 2026-12-03 20:17:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:10:11 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=16
2026-12-03 20:10:20 UTC  CROP  P03 P03_c01.jpg scan_box=1110,513,1519,640 size=700x217
2026-12-03 20:10:20 UTC  CROP  P05 P05_c01.jpg scan_box=1180,795,1554,900 size=700x197
2026-12-03 20:10:20 UTC  CROP  P06 P06_c01.jpg scan_box=235,1137,622,1310 size=700x313
2026-12-03 20:10:20 UTC  CROP  P07 P07_c01.jpg scan_box=560,1209,852,1342 size=700x319
2026-12-03 20:10:20 UTC  CROP  P08 P08_c01.jpg scan_box=240,1366,510,1517 size=700x391
2026-12-03 20:10:20 UTC  CROP  P14 P14_c01.jpg scan_box=1263,1877,1511,1989 size=700x316
2026-12-03 20:10:20 UTC  CROP  P15 P15_c01.jpg scan_box=797,1955,1227,2128 size=700x282
2026-12-03 20:10:20 UTC  CROP  P15 P15_c02.jpg scan_box=1204,1936,1632,2089 size=700x250
2026-12-03 20:10:20 UTC  CROP  P16 P16_c01.jpg scan_box=1391,1987,1634,2130 size=700x412
2026-12-03 20:10:20 UTC  CROP  P17 P17_c01.jpg scan_box=15,1080,427,1547 size=618x700 on=page.jpg
2026-12-03 20:10:21 UTC  CROP  P17 P17_c02.jpg scan_box=15,1407,511,1961 size=627x700 on=page.jpg
2026-12-03 20:10:36 UTC  READINGS  places=9 letters=9 seen_sha256=4781be1440a188353ca509d7de55b2c191d18a5d843a0b71612c5c46e62334d6
2026-12-03 20:10:58 UTC  CROP  X01 X01_c01.jpg scan_box=1199,2036,1646,2145 size=700x171 on=G03
2026-12-03 20:11:33 UTC  APPLY  places=9 changed=6 page_sha256=211fe289dc7c10d83facbc618fc294b18f0e5f83005d903568d5d9e20157282c answers_sha256=aee2242ddc0767e0db0e85be0fe583e7727103bff977ca98105ee06ce08877ab unknown_commands=0
2026-12-03 20:11:33 UTC  DONE  all conditions hold
2026-12-03 20:16:50 UTC  DONE  all conditions hold
2026-12-03 20:17:52 UTC  DONE  all conditions hold
```

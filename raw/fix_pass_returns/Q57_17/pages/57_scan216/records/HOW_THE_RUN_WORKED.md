# How the run worked: Q57_17_57_216

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_17_57_216

Page: cote 57, scan 216. Written by tools/done.py from out/progress.log, 2026-12-03 15:08:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:03:59 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=18
2026-12-03 15:04:49 UTC  CROP  P01 P01_c01.jpg scan_box=306,93,982,172 size=700x82
2026-12-03 15:04:49 UTC  CROP  P02 P02_c01.jpg scan_box=952,357,1546,462 size=700x124
2026-12-03 15:04:49 UTC  CROP  P03 P03_c01.jpg scan_box=1484,453,1683,536 size=700x292
2026-12-03 15:04:49 UTC  CROP  P05 P05_c01.jpg scan_box=1305,627,1576,751 size=700x320
2026-12-03 15:04:50 UTC  CROP  P07 P07_c01.jpg scan_box=404,1130,549,1204 size=700x357
2026-12-03 15:04:50 UTC  CROP  P08 P08_c01.jpg scan_box=363,1218,421,1285 size=606x700
2026-12-03 15:04:50 UTC  CROP  P10 P10_c01.jpg scan_box=1304,1572,1657,1673 size=700x200 on=G05
2026-12-03 15:04:50 UTC  CROP  P11 P11_c01.jpg scan_box=385,1686,734,1778 size=700x185
2026-12-03 15:04:50 UTC  CROP  P12 P12_c01.jpg scan_box=1071,1686,1494,1783 size=700x161
2026-12-03 15:04:51 UTC  CROP  P12 P12_c02.jpg scan_box=619,1792,826,1887 size=700x321
2026-12-03 15:04:51 UTC  CROP  P15 P15_c01.jpg scan_box=1459,2009,1666,2101 size=700x311
2026-12-03 15:04:51 UTC  CROP  P17 P17_c01.jpg scan_box=1019,2097,1182,2174 size=700x331
2026-12-03 15:04:51 UTC  CROP  P18 P18_c01.jpg scan_box=1477,2149,1726,2214 size=700x183
2026-12-03 15:05:31 UTC  CROP  P16 P16_c01.jpg scan_box=773,2096,983,2173 size=700x257
2026-12-03 15:06:01 UTC  READINGS  places=12 letters=24 seen_sha256=bcec901251c54c1dda2e507d4de687f5ca09a61fb62b70d6ddea505ea5e2b1aa
2026-12-03 15:08:35 UTC  APPLY  places=12 changed=3 page_sha256=68baa5191799e22889622efcd4ccb0ec4b6cf920230d8c36aedee7748272219c answers_sha256=9696802834e818fc02f3dc363ab935593dbd175bc178d2da38fdde709924c4ab unknown_commands=0
2026-12-03 15:08:35 UTC  DONE  all conditions hold
```

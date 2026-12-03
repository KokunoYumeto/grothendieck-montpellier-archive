# How the run worked: Q157x2_76_157-2_380

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_76_157-2_380

Page: cote 157-2, scan 380. Written by tools/done.py from out/progress.log, 2026-12-03 18:20:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:17:41 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=20
2026-12-03 18:18:51 UTC  CROP  P04 P04_c01.jpg scan_box=1183,325,1373,416 size=700x335
2026-12-03 18:18:51 UTC  CROP  P06 P06_c01.jpg scan_box=581,1014,1066,1123 size=700x157
2026-12-03 18:18:51 UTC  CROP  P08 P08_c01.jpg scan_box=1244,1105,1364,1167 size=700x362
2026-12-03 18:18:51 UTC  CROP  P09 P09_c01.jpg scan_box=507,1275,611,1362 size=700x586
2026-12-03 18:18:51 UTC  CROP  P12 P12_c01.jpg scan_box=786,1290,1425,1403 size=700x124
2026-12-03 18:18:52 UTC  CROP  P13 P13_c01.jpg scan_box=263,1481,433,1586 size=700x432
2026-12-03 18:18:52 UTC  CROP  P14 P14_c01.jpg scan_box=453,1444,602,1541 size=700x456
2026-12-03 18:18:52 UTC  CROP  X01 X01_c01.jpg scan_box=685,1154,844,1226 size=700x317 on=G02
2026-12-03 18:18:52 UTC  CROP  X02 X02_c01.jpg scan_box=392,1689,468,1740 size=700x470 on=G02
2026-12-03 18:18:52 UTC  CROP  X03 X03_c01.jpg scan_box=275,1778,426,1878 size=700x464 on=G03
2026-12-03 18:19:17 UTC  READINGS  places=7 letters=7 seen_sha256=920d9c2f4ca8cdf35efcf36e9ee50c6126f187001edf5c766bbe47d2cc3f25e5
2026-12-03 18:20:32 UTC  APPLY  places=7 changed=6 page_sha256=4dfcd6ff3c2ed2ea2fa672f0ad0796923d78454b35d950abec58fa95fc0611d2 answers_sha256=bc4d31f7c9b2ca068a1183236f8979afb6b10a1d70765332529faef99c7dc1cf unknown_commands=0
2026-12-03 18:20:32 UTC  DONE  all conditions hold
```

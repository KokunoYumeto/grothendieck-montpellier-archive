# How the run worked: Q157x4_04_157-4_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_04_157-4_017

Page: cote 157-4, scan 17. Written by tools/done.py from out/progress.log, 2026-12-03 15:35:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:28:57 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=29
2026-12-03 15:29:56 UTC  CROP  P01 P01_c01.jpg scan_box=443,173,671,374 size=700x617
2026-12-03 15:29:57 UTC  CROP  P01 P01_c02.jpg scan_box=367,511,738,624 size=700x213
2026-12-03 15:29:57 UTC  CROP  P02 P02_c01.jpg scan_box=1316,98,1507,174 size=700x279
2026-12-03 15:29:57 UTC  CROP  P03 P03_c01.jpg scan_box=976,200,1358,283 size=700x152
2026-12-03 15:29:57 UTC  CROP  P08 P08_c01.jpg scan_box=1163,546,1275,633 size=700x544
2026-12-03 15:29:58 UTC  CROP  P09 P09_c01.jpg scan_box=1455,553,1665,668 size=700x383
2026-12-03 15:29:58 UTC  CROP  P10 P10_c01.jpg scan_box=538,685,987,775 size=700x140
2026-12-03 15:29:58 UTC  CROP  P13 P13_c01.jpg scan_box=826,785,951,851 size=700x370
2026-12-03 15:29:58 UTC  CROP  P15 P15_c01.jpg scan_box=389,1310,535,1401 size=700x436
2026-12-03 15:29:59 UTC  CROP  P16 P16_c01.jpg scan_box=1033,1250,1126,1309 size=700x444
2026-12-03 15:29:59 UTC  CROP  P19 P19_c01.jpg scan_box=1265,1428,1326,1483 size=700x631
2026-12-03 15:29:59 UTC  CROP  P21 P21_c01.jpg scan_box=1491,1529,1613,1600 size=700x407
2026-12-03 15:29:59 UTC  CROP  P27 P27_c01.jpg scan_box=275,2091,452,2172 size=700x320
2026-12-03 15:30:00 UTC  CROP  P28 P28_c01.jpg scan_box=277,2163,488,2250 size=700x289
2026-12-03 15:30:00 UTC  CROP  X01 X01_c01.jpg scan_box=966,681,1218,755 size=700x206 on=G02
2026-12-03 15:31:13 UTC  CROP  P21 P21_c02.jpg scan_box=1489,1485,1600,1557 size=700x454 on=G04
2026-12-03 15:31:13 UTC  CROP  X02 X02_c01.jpg scan_box=1010,567,1202,655 size=700x321 on=G02
2026-12-03 15:32:04 UTC  READINGS  places=13 letters=13 seen_sha256=9c7f72c05307f2226e19c3a3e43d38209a5e0f1423d65d33b0dbb14efdeda65b
2026-12-03 15:33:09 UTC  CROP  X03 X03_c01.jpg scan_box=975,293,1139,373 size=700x341 on=G01
2026-12-03 15:35:05 UTC  APPLY  places=13 changed=10 page_sha256=f0d250e0a736755978a009b18ed50f36fae08c468af14d44da1ab7e21cde865a answers_sha256=fc165f856666526a98b73e5291dbc6a8dfc4c76a6d4ad0481242d38246a28caa unknown_commands=0
2026-12-03 15:35:05 UTC  DONE  all conditions hold
```

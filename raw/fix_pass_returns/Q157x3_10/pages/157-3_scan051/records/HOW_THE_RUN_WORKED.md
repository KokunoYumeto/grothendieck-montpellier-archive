# How the run worked: Q157x3_10_157-3_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_10_157-3_051

Page: cote 157-3, scan 51. Written by tools/done.py from out/progress.log, 2026-12-03 17:18:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:03:28 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=32
2026-12-03 17:05:14 UTC  CROP  P02 P02_c01.jpg scan_box=1199,122,1280,180 size=700x501
2026-12-03 17:05:14 UTC  CROP  P04 P04_c01.jpg scan_box=213,111,406,189 size=700x283
2026-12-03 17:05:14 UTC  CROP  P11 P11_c01.jpg scan_box=1012,525,1428,630 size=700x177
2026-12-03 17:05:15 UTC  CROP  P12 P12_c01.jpg scan_box=542,616,1055,707 size=700x124
2026-12-03 17:05:15 UTC  CROP  P14 P14_c01.jpg scan_box=327,662,817,788 size=700x180
2026-12-03 17:05:15 UTC  CROP  P16 P16_c01.jpg scan_box=1360,640,1597,716 size=700x224
2026-12-03 17:05:16 UTC  CROP  P17 P17_c01.jpg scan_box=945,712,1160,790 size=700x254
2026-12-03 17:05:16 UTC  CROP  P18 P18_c01.jpg scan_box=1151,698,1383,788 size=700x272
2026-12-03 17:05:16 UTC  CROP  P19 P19_c01.jpg scan_box=1523,669,1664,769 size=700x496
2026-12-03 17:05:17 UTC  CROP  P20 P20_c01.jpg scan_box=315,774,855,915 size=700x183
2026-12-03 17:05:17 UTC  CROP  P23 P23_c01.jpg scan_box=395,1013,541,1086 size=700x350 on=G03
2026-12-03 17:05:17 UTC  CROP  P24 P24_c01.jpg scan_box=470,1116,804,1211 size=700x199 on=G03
2026-12-03 17:05:18 UTC  CROP  P25 P25_c01.jpg scan_box=498,1348,726,1417 size=700x212 on=G03
2026-12-03 17:05:18 UTC  CROP  P26 P26_c01.jpg scan_box=763,1491,993,1589 size=700x298
2026-12-03 17:05:18 UTC  CROP  P27 P27_c01.jpg scan_box=653,1651,757,1712 size=700x411
2026-12-03 17:05:19 UTC  CROP  P29 P29_c01.jpg scan_box=1037,1643,1220,1742 size=700x379 on=G04
2026-12-03 17:05:19 UTC  CROP  P30 P30_c01.jpg scan_box=662,1835,971,1940 size=700x238 on=page.jpg
2026-12-03 17:05:19 UTC  CROP  P30 P30_c02.jpg scan_box=936,1826,1245,1928 size=700x231 on=page.jpg
2026-12-03 17:05:20 UTC  CROP  P32 P32_c01.jpg scan_box=988,1900,1134,1970 size=700x336
2026-12-03 17:09:09 UTC  CROP  P12 P12_c02.jpg scan_box=1055,585,1398,680 size=700x194
2026-12-03 17:09:10 UTC  CROP  P30 P30_c03.jpg scan_box=982,1768,1178,1854 size=700x307 on=G04
2026-12-03 17:10:13 UTC  READINGS  places=18 letters=18 seen_sha256=04abd16beefbb692c22cd837eff01b6ee3c009e339b80c4cd69e302f00d53ee0
2026-12-03 17:14:24 UTC  CROP  X01 X01_c01.jpg scan_box=1400,673,1663,780 size=700x285 on=G02
2026-12-03 17:14:24 UTC  CROP  X02 X02_c01.jpg scan_box=1418,1018,1659,1101 size=700x241 on=G03
2026-12-03 17:17:56 UTC  APPLY  places=18 changed=18 page_sha256=b28a1313ec1ebd2fb6d3027cc1cb59e87ae27845760509e90dd402ee4d46ef29 answers_sha256=2c7fce37875daf803b87045a5010bc35aa38dd15e872ceab55614147b2a22001 unknown_commands=0
2026-12-03 17:17:56 UTC  DONE  all conditions hold
2026-12-03 17:18:31 UTC  DONE  all conditions hold
```

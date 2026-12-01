# How the run worked: FIXA68_83_114

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA68_83_114

Page: cote 83, scan 114. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:14:35 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=14
2026-12-01 15:14:51 UTC  CROP  P01 P01_c01.jpg scan_box=583,31,814,166 size=700x409
2026-12-01 15:14:51 UTC  CROP  P02 P02_c01.jpg scan_box=828,32,1015,202 size=700x636
2026-12-01 15:14:51 UTC  CROP  P03 P03_c01.jpg scan_box=547,237,849,344 size=700x248
2026-12-01 15:14:52 UTC  CROP  P03 P03_c02.jpg scan_box=973,242,1257,339 size=700x239
2026-12-01 15:14:52 UTC  CROP  P04 P04_c01.jpg scan_box=767,351,1003,496 size=700x430
2026-12-01 15:14:52 UTC  CROP  P05 P05_c01.jpg scan_box=1417,468,1654,640 size=700x508
2026-12-01 15:14:52 UTC  CROP  P07 P07_c01.jpg scan_box=581,659,801,771 size=700x356
2026-12-01 15:14:52 UTC  CROP  P08 P08_c01.jpg scan_box=1321,640,1555,744 size=700x311
2026-12-01 15:14:52 UTC  CROP  P09 P09_c01.jpg scan_box=984,1680,1458,1772 size=700x136
2026-12-01 15:14:52 UTC  CROP  P09 P09_c02.jpg scan_box=315,896,933,1165 size=700x305
2026-12-01 15:14:52 UTC  CROP  P09 P09_c03.jpg scan_box=669,1484,1008,1611 size=700x262
2026-12-01 15:14:52 UTC  CROP  P10 P10_c01.jpg scan_box=303,1753,1006,1883 size=700x129
2026-12-01 15:14:52 UTC  CROP  P11 P11_c01.jpg scan_box=313,1996,812,2113 size=700x164
2026-12-01 15:14:52 UTC  CROP  P12 P12_c01.jpg scan_box=846,2076,964,2171 size=700x564
2026-12-01 15:14:52 UTC  CROP  P14 P14_c01.jpg scan_box=1095,2153,1319,2260 size=700x334
2026-12-01 15:14:52 UTC  CROP  P17 P17_c01.jpg scan_box=1075,2284,1178,2342 size=700x394
2026-12-01 15:14:52 UTC  CROP  P19 P19_c01.jpg scan_box=15,1982,894,2350 size=700x293 on=page.jpg
2026-12-01 15:14:52 UTC  CROP  P19 P19_c02.jpg scan_box=526,2065,699,2230 size=700x668
2026-12-01 15:14:52 UTC  CROP  P19 P19_c03.jpg scan_box=100,2131,376,2290 size=700x403
2026-12-01 15:15:19 UTC  CROP  P09 P09_c04.jpg scan_box=808,893,1591,1113 size=700x197
2026-12-01 15:15:19 UTC  CROP  P09 P09_c05.jpg scan_box=305,1155,966,1329 size=700x184
2026-12-01 15:15:19 UTC  CROP  P09 P09_c06.jpg scan_box=959,1199,1585,1325 size=700x141
2026-12-01 15:15:19 UTC  CROP  P09 P09_c07.jpg scan_box=317,1465,961,1676 size=700x229
2026-12-01 15:15:19 UTC  CROP  P09 P09_c08.jpg scan_box=648,1674,1220,1782 size=700x132
2026-12-01 15:15:19 UTC  CROP  P10 P10_c02.jpg scan_box=959,1732,1598,1885 size=700x168
2026-12-01 15:15:19 UTC  CROP  P16 P16_c01.jpg scan_box=271,2298,619,2341 size=700x86
2026-12-01 15:15:19 UTC  CROP  P19 P19_c04.jpg scan_box=15,2166,519,2354 size=700x261 on=page.jpg
2026-12-01 15:16:23 UTC  READINGS  places=15 letters=24 seen_sha256=8425a47363e17b143280a3e2622331e1365e6ab9b680ce7428b2a48c35860017
2026-12-01 15:16:58 UTC  CROP  P16 P16_c02.jpg scan_box=497,2283,700,2343 size=700x207 on=G05
2026-12-01 15:16:58 UTC  CROP  P03 P03_c03.jpg scan_box=733,231,849,344 size=700x682
2026-12-01 15:16:58 UTC  CROP  P09 P09_c09.jpg scan_box=665,1680,1166,1782 size=700x143 on=G02
2026-12-01 15:16:58 UTC  CROP  P19 P19_c05.jpg scan_box=143,2234,603,2354 size=700x183 on=page.jpg
2026-12-01 15:18:01 UTC  APPLY  places=15 changed=5 page_sha256=68737230899c2c1c5f722973d591d4eed9d2174799147532370a0ccef28bb046 answers_sha256=c25c9c8ece2c4769b8cffd4f205fbe4b821d986cce2d0cf154021e89e092c52b unknown_commands=0
2026-12-01 15:18:03 UTC  DONE  all conditions hold
2026-12-01 15:39:38 UTC  DONE  all conditions hold
```

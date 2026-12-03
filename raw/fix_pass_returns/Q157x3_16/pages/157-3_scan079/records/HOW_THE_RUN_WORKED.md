# How the run worked: Q157x3_16_157-3_079

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_16_157-3_079

Page: cote 157-3, scan 79. Written by tools/done.py from out/progress.log, 2026-12-03 18:46:26 UTC.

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
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:23:58 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=19
2026-12-03 18:24:41 UTC  CROP  P02 P02_c01.jpg scan_box=588,322,918,395 size=700x155
2026-12-03 18:24:41 UTC  CROP  P03 P03_c01.jpg scan_box=997,310,1078,373 size=700x544
2026-12-03 18:24:41 UTC  CROP  P06 P06_c01.jpg scan_box=1283,713,1516,837 size=700x373
2026-12-03 18:24:41 UTC  CROP  P09 P09_c01.jpg scan_box=862,1149,949,1223 size=700x595
2026-12-03 18:24:41 UTC  CROP  P14 P14_c01.jpg scan_box=991,1294,1575,1408 size=700x137
2026-12-03 18:24:41 UTC  CROP  P16 P16_c01.jpg scan_box=1353,1794,1465,1896 size=700x638
2026-12-03 18:24:42 UTC  CROP  P17 P17_c01.jpg scan_box=1108,1940,1389,2029 size=700x222
2026-12-03 18:24:42 UTC  CROP  P18 P18_c01.jpg scan_box=1327,2123,1478,2210 size=700x403
2026-12-03 18:24:42 UTC  CROP  P19 P19_c01.jpg scan_box=1468,2099,1659,2189 size=700x330
2026-12-03 18:24:42 UTC  CROP  P20 P20_c01.jpg scan_box=19,1910,433,2332 size=687x700 on=G04
2026-12-03 18:24:42 UTC  CROP  X01 X01_c01.jpg scan_box=1071,1046,1184,1117 size=700x440 on=G02
2026-12-03 18:24:42 UTC  CROP  X02 X02_c01.jpg scan_box=623,1393,708,1459 size=700x544 on=G03
2026-12-03 18:27:24 UTC  READINGS  places=10 letters=10 seen_sha256=baf41d7ac3db6fa06d2b10d08c5326c37608d1ef443ac485f511fe16e56db5fa
2026-12-03 18:29:28 UTC  CROP  X03 X03_c01.jpg scan_box=1151,301,1542,388 size=700x156 on=G01
2026-12-03 18:30:33 UTC  APPLY  places=10 changed=11 page_sha256=6c23ea6a1ad58175bb8e861b9079dddf6546d7b02b7cce3d8a30dc07bc6a8a30 answers_sha256=baf159d30b8e4ac7c9da2fcd60fe733da4c465e227fcf7d2dab63de433b96260 unknown_commands=0
2026-12-03 18:30:33 UTC  DONE  all conditions hold
2026-12-03 18:46:26 UTC  DONE  all conditions hold
```

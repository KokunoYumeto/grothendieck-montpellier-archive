# How the run worked: Q157x2_58_157-2_291

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_58_157-2_291

Page: cote 157-2, scan 291. Written by tools/done.py from out/progress.log, 2026-12-03 17:19:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:10:39 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=29
2026-12-03 17:12:16 UTC  CROP  P01 P01_c01.jpg scan_box=830,111,1142,191 size=700x179
2026-12-03 17:12:17 UTC  CROP  P02 P02_c01.jpg scan_box=550,171,1176,267 size=700x107
2026-12-03 17:12:18 UTC  CROP  P03 P03_c01.jpg scan_box=633,344,1193,430 size=700x108
2026-12-03 17:12:18 UTC  CROP  P06 P06_c01.jpg scan_box=1392,650,1544,711 size=700x281
2026-12-03 17:12:18 UTC  CROP  P07 P07_c01.jpg scan_box=546,716,654,793 size=700x499
2026-12-03 17:12:18 UTC  CROP  P09 P09_c01.jpg scan_box=288,830,429,901 size=700x352
2026-12-03 17:12:19 UTC  CROP  P13 P13_c01.jpg scan_box=584,1048,972,1163 size=700x207
2026-12-03 17:12:19 UTC  CROP  P13 P13_c02.jpg scan_box=1095,1049,1273,1159 size=700x433
2026-12-03 17:12:19 UTC  CROP  P15 P15_c01.jpg scan_box=538,1242,865,1325 size=700x178
2026-12-03 17:12:19 UTC  CROP  P18 P18_c01.jpg scan_box=587,1565,928,1667 size=700x209
2026-12-03 17:12:19 UTC  CROP  P18 P18_c02.jpg scan_box=1045,1565,1544,1658 size=700x130
2026-12-03 17:12:19 UTC  CROP  P21 P21_c01.jpg scan_box=1206,1715,1501,1804 size=700x211
2026-12-03 17:12:20 UTC  CROP  P25 P25_c01.jpg scan_box=674,1991,793,2060 size=700x406
2026-12-03 17:12:20 UTC  CROP  P27 P27_c01.jpg scan_box=1461,2114,1568,2161 size=700x307
2026-12-03 17:12:20 UTC  CROP  P28 P28_c01.jpg scan_box=1142,2180,1269,2250 size=700x386
2026-12-03 17:13:59 UTC  READINGS  places=13 letters=13 seen_sha256=ffcce7d5dd19e5bde31d98ed1fbf9c3bd6fd1246d4904ea48686bb323555a8af
2026-12-03 17:14:18 UTC  CROP  X01 X01_c01.jpg scan_box=223,96,722,302 size=700x289 on=G01
2026-12-03 17:14:18 UTC  CROP  X02 X02_c01.jpg scan_box=1173,100,1622,253 size=700x239 on=G01
2026-12-03 17:19:34 UTC  APPLY  places=13 changed=11 page_sha256=1237d9bf01057208dae00444a1cea2d152e0db53670e87a91825e27b1e66487e answers_sha256=3bd5f051697b6a56e4c897f9e7c722de31bb7c8f06beb8ad8b8a0f61347d7938 unknown_commands=2
2026-12-03 17:19:34 UTC  DONE  all conditions hold
```

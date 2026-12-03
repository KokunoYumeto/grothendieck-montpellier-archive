# How the run worked: Q157x3_03_157-3_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_03_157-3_014

Page: cote 157-3, scan 14. Written by tools/done.py from out/progress.log, 2026-12-03 18:22:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:19:06 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=19
2026-12-03 18:19:42 UTC  CROP  P06 P06_c01.jpg scan_box=886,791,993,854 size=700x412
2026-12-03 18:19:42 UTC  CROP  P08 P08_c01.jpg scan_box=472,1053,850,1139 size=700x159
2026-12-03 18:19:42 UTC  CROP  P09 P09_c01.jpg scan_box=283,1189,522,1283 size=700x275
2026-12-03 18:19:42 UTC  CROP  P10 P10_c01.jpg scan_box=692,1132,1095,1249 size=700x203
2026-12-03 18:19:43 UTC  CROP  P12 P12_c01.jpg scan_box=629,1521,724,1629 size=616x700
2026-12-03 18:19:43 UTC  CROP  P12 P12_c02.jpg scan_box=901,1518,1048,1601 size=700x395
2026-12-03 18:19:43 UTC  CROP  P14 P14_c01.jpg scan_box=1398,1659,1515,1756 size=700x580
2026-12-03 18:19:43 UTC  CROP  P18 P18_c01.jpg scan_box=807,2161,982,2244 size=700x332
2026-12-03 18:19:43 UTC  CROP  P19 P19_c01.jpg scan_box=1329,2128,1591,2247 size=700x318
2026-12-03 18:20:38 UTC  READINGS  places=8 letters=8 seen_sha256=5d31c65f5e00ee5aead2e6e3209c9ccc681c815a14531659130d93395b866481
2026-12-03 18:21:56 UTC  CROP  X01 X01_c01.jpg scan_box=527,163,791,246 size=700x220 on=G01
2026-12-03 18:22:36 UTC  APPLY  places=8 changed=5 page_sha256=e96e1bf12bdfa65051332f2a5898924b1af2c0c35ba9c7c07d160f3b4543053c answers_sha256=135d9364994674362a7fdb5658932bd98befbc882cccc03399829b9f0918e30d unknown_commands=0
2026-12-03 18:22:36 UTC  DONE  all conditions hold
```

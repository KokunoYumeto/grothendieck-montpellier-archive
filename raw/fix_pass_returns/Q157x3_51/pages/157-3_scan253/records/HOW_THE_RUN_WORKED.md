# How the run worked: Q157x3_51_157-3_253

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_51_157-3_253

Page: cote 157-3, scan 253. Written by tools/done.py from out/progress.log, 2026-12-03 15:26:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:21:53 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=14
2026-12-03 15:22:57 UTC  CROP  P01 P01_c01.jpg scan_box=517,123,691,229 size=700x426
2026-12-03 15:22:57 UTC  CROP  P01 P01_c02.jpg scan_box=1065,130,1514,200 size=700x109
2026-12-03 15:22:57 UTC  CROP  P02 P02_c01.jpg scan_box=1400,214,1560,277 size=700x276
2026-12-03 15:22:57 UTC  CROP  P04 P04_c01.jpg scan_box=350,453,567,554 size=700x326
2026-12-03 15:22:58 UTC  CROP  P05 P05_c01.jpg scan_box=1525,411,1662,500 size=700x455
2026-12-03 15:22:58 UTC  CROP  P06 P06_c01.jpg scan_box=198,902,305,1009 size=700x700 on=G03
2026-12-03 15:22:58 UTC  CROP  P07 P07_c01.jpg scan_box=960,1131,1341,1259 size=700x235 on=G03
2026-12-03 15:22:58 UTC  CROP  P09 P09_c01.jpg scan_box=886,1483,1048,1565 size=700x354
2026-12-03 15:22:59 UTC  CROP  P10 P10_c01.jpg scan_box=619,1644,786,1780 size=700x570
2026-12-03 15:22:59 UTC  CROP  P10 P10_c02.jpg scan_box=782,1598,1144,1709 size=700x215
2026-12-03 15:23:00 UTC  CROP  P11 P11_c01.jpg scan_box=315,1971,602,2076 size=700x256
2026-12-03 15:23:00 UTC  CROP  P13 P13_c01.jpg scan_box=1035,2136,1183,2228 size=700x435
2026-12-03 15:23:01 UTC  CROP  P14 P14_c01.jpg scan_box=720,2252,829,2338 size=700x552
2026-12-03 15:24:14 UTC  READINGS  places=11 letters=11 seen_sha256=1ebe467b326c9f7e909eb2a4ecf1e379d79377f77b053139618b1ec9a80501dd
2026-12-03 15:25:18 UTC  CROP  P13 P13_c02.jpg scan_box=1036,2131,1479,2242 size=700x175
2026-12-03 15:26:05 UTC  APPLY  places=11 changed=10 page_sha256=70e2fda633ee80969bf2fde83cd350a058197f0d649f9581394b41a1d03532bc answers_sha256=3259a888d2144d6f81c3a6a25ca0c3095c18006b77fa1b537922033c3db0fdf8 unknown_commands=0
2026-12-03 15:26:06 UTC  DONE  all conditions hold
```

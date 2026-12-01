# How the run worked: N34_15_34_166

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_15_34_166

Page: cote 34, scan 166. Written by tools/done.py from out/progress.log, 2026-12-01 18:09:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:41:51 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=9
2026-12-01 17:43:06 UTC  CROP  P08 P08_c01.jpg scan_box=748,693,813,754 size=700x657
2026-12-01 17:43:06 UTC  CROP  P09 P09_c01.jpg scan_box=712,808,781,878 size=690x700
2026-12-01 17:43:07 UTC  CROP  P09 P09_c02.jpg scan_box=975,807,1175,889 size=700x287
2026-12-01 17:43:07 UTC  CROP  P10 P10_c01.jpg scan_box=1344,945,1608,1050 size=700x278 on=G01
2026-12-01 17:43:07 UTC  CROP  P12 P12_c01.jpg scan_box=290,1269,446,1330 size=700x274
2026-12-01 17:43:08 UTC  CROP  P13 P13_c01.jpg scan_box=816,1235,895,1351 size=477x700
2026-12-01 17:43:08 UTC  CROP  P13 P13_c02.jpg scan_box=1164,1210,1259,1329 size=559x700
2026-12-01 17:43:08 UTC  CROP  P15 P15_c01.jpg scan_box=743,1548,852,1629 size=700x520
2026-12-01 17:43:09 UTC  CROP  P16 P16_c01.jpg scan_box=592,1663,679,1743 size=700x644
2026-12-01 17:43:09 UTC  CROP  P16 P16_c02.jpg scan_box=995,1620,1113,1716 size=700x569
2026-12-01 17:43:10 UTC  CROP  P18 P18_c01.jpg scan_box=1448,1742,1517,1816 size=653x700
2026-12-01 17:44:03 UTC  READINGS  places=8 letters=16 seen_sha256=222386120f07620cd32610790e888e19525c7439f627321a87a76350ac722b42
2026-12-01 17:44:40 UTC  CROP  P12 P12_c02.jpg scan_box=389,1166,918,1238 size=700x95
2026-12-01 17:45:47 UTC  APPLY  places=8 changed=5 page_sha256=7e55d1ac63b2661c35e059c44353b80229ef4c7c9b770439131375aafa2e6e19 answers_sha256=765c621e1d9af338217f9f0544a2ffd719c8865adb5b6b68f13875f3396a563c unknown_commands=0
2026-12-01 17:45:47 UTC  DONE  all conditions hold
2026-12-01 18:09:40 UTC  DONE  all conditions hold
```

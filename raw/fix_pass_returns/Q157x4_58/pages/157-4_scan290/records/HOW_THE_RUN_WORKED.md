# How the run worked: Q157x4_58_157-4_290

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_58_157-4_290

Page: cote 157-4, scan 290. Written by tools/done.py from out/progress.log, 2026-12-03 16:29:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:53:19 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=17
2026-12-03 15:55:32 UTC  CROP  P01 P01_c01.jpg scan_box=173,95,312,199 size=700x524
2026-12-03 15:55:33 UTC  CROP  P02 P02_c01.jpg scan_box=832,158,925,250 size=700x692
2026-12-03 15:55:33 UTC  CROP  P03 P03_c01.jpg scan_box=227,463,476,558 size=700x267
2026-12-03 15:55:33 UTC  CROP  P06 P06_c01.jpg scan_box=585,951,871,1142 size=700x467
2026-12-03 15:55:33 UTC  CROP  P09 P09_c01.jpg scan_box=590,1673,1080,1798 size=700x179
2026-12-03 15:55:33 UTC  CROP  P16 P16_c01.jpg scan_box=386,2100,698,2200 size=700x224 on=M02
2026-12-03 15:55:34 UTC  CROP  P18 P18_c01.jpg scan_box=42,83,382,426 size=694x700 on=G01
2026-12-03 15:55:34 UTC  CROP  P19 P19_c01.jpg scan_box=133,1421,367,1773 size=465x700 on=G03
2026-12-03 15:55:34 UTC  CROP  P20 P20_c01.jpg scan_box=202,2001,622,2318 size=700x528 on=M02
2026-12-03 15:55:34 UTC  CROP  P21 P21_c01.jpg scan_box=1366,1986,1660,2182 size=700x467 on=G04
2026-12-03 15:55:34 UTC  CROP  P22 P22_c01.jpg scan_box=1508,2211,1660,2347 size=700x626 on=G04
2026-12-03 15:55:35 UTC  CROP  X01 X01_c01.jpg scan_box=1051,620,1585,716 size=700x126 on=G02
2026-12-03 15:58:00 UTC  READINGS  places=11 letters=11 seen_sha256=476e053596771deba4b4999d5ae80a12b093688807ef5af1d35fee6f14808ec3
2026-12-03 16:00:40 UTC  CROP  P20 P20_c02.jpg scan_box=441,1856,754,2106 size=700x559 on=M02
2026-12-03 16:00:41 UTC  CROP  P15 P15_c01.jpg scan_box=862,1878,1260,2059 size=700x318 on=G03
2026-12-03 16:01:41 UTC  CROP  X02 X02_c01.jpg scan_box=869,1883,1245,2055 size=700x320 on=G03
2026-12-03 16:01:42 UTC  CROP  X03 X03_c01.jpg scan_box=459,1948,572,2004 size=700x347 on=M02
2026-12-03 16:01:42 UTC  CROP  X04 X04_c01.jpg scan_box=228,741,445,853 size=700x361 on=G02
2026-12-03 16:04:05 UTC  APPLY  places=11 changed=13 page_sha256=6415e682b7325d40d23963f8f49109a1a20623672c0234a1f26b63100958e4d3 answers_sha256=bf92dd57df4b0fc93832705fd34bc3c9457a9cc4b3f8959005b53aadd785f134 unknown_commands=0
2026-12-03 16:04:06 UTC  DONE  all conditions hold
2026-12-03 16:29:30 UTC  DONE  all conditions hold
```

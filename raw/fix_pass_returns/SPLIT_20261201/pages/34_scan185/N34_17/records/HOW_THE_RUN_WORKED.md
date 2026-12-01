# How the run worked: N34_17_34_185

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_17_34_185

Page: cote 34, scan 185. Written by tools/done.py from out/progress.log, 2026-12-01 18:09:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:45:36 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=8
2026-12-01 17:46:29 UTC  CROP  P03 P03_c01.jpg scan_box=623,315,722,404 size=700x629
2026-12-01 17:46:29 UTC  CROP  P16 P16_c01.jpg scan_box=1082,1267,1416,1353 size=700x180
2026-12-01 17:46:31 UTC  CROP  P17 P17_c01.jpg scan_box=544,1348,684,1420 size=700x360 on=M01
2026-12-01 17:46:32 UTC  CROP  P20 P20_c01.jpg scan_box=811,1441,906,1507 size=700x486
2026-12-01 17:46:33 UTC  CROP  P27 P27_c01.jpg scan_box=613,1962,786,2028 size=700x267
2026-12-01 17:46:34 UTC  CROP  P28 P28_c01.jpg scan_box=330,2042,425,2122 size=700x589
2026-12-01 17:46:35 UTC  CROP  P28 P28_c02.jpg scan_box=425,2019,603,2115 size=700x378
2026-12-01 17:46:36 UTC  CROP  P29 P29_c01.jpg scan_box=1327,1939,1524,2067 size=700x455
2026-12-01 17:46:37 UTC  CROP  P30 P30_c01.jpg scan_box=19,1386,301,1625 size=700x593
2026-12-01 17:46:38 UTC  CROP  P30 P30_c02.jpg scan_box=19,1566,261,1798 size=700x671
2026-12-01 17:47:51 UTC  READINGS  places=8 letters=16 seen_sha256=3104bb262845cef966f9d88360eacad440aaa693d099d6204d47ec57d2d0e9be
2026-12-01 17:48:44 UTC  CROP  P28 P28_c03.jpg scan_box=1099,2064,1342,2134 size=700x202
2026-12-01 17:50:08 UTC  APPLY  places=8 changed=4 page_sha256=917c59aab4e46839cf4fe9ad7f7bd683f7afabb4b1d5dd8d85062ae721883fec answers_sha256=3b235cadf6bad955e631ec1309cc0c627f482715e6c334d7906fb402c4f8fb89 unknown_commands=0
2026-12-01 17:50:08 UTC  DONE  all conditions hold
2026-12-01 18:09:48 UTC  DONE  all conditions hold
```

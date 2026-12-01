# How the run worked: FIXA86_77_123

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA86_77_123

Page: cote 77, scan 123. Written by tools/done.py from out/progress.log, 2026-12-01 11:25:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:40:09 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=0
2026-12-01 10:40:43 UTC  CROP  P02 P02_c01.jpg scan_box=1212,354,1360,415 size=700x289
2026-12-01 10:40:43 UTC  CROP  P03 P03_c01.jpg scan_box=1063,449,1643,506 size=700x69
2026-12-01 10:40:44 UTC  CROP  P04 P04_c01.jpg scan_box=1273,507,1613,556 size=700x101
2026-12-01 10:40:44 UTC  CROP  P05 P05_c01.jpg scan_box=608,603,685,649 size=700x418
2026-12-01 10:40:44 UTC  CROP  P06 P06_c01.jpg scan_box=255,619,702,758 size=700x218
2026-12-01 10:40:45 UTC  CROP  P07 P07_c01.jpg scan_box=991,673,1099,749 size=700x493
2026-12-01 10:40:45 UTC  CROP  P09 P09_c01.jpg scan_box=1046,761,1126,848 size=644x700
2026-12-01 10:40:46 UTC  CROP  P10 P10_c01.jpg scan_box=538,823,669,891 size=700x363
2026-12-01 10:40:46 UTC  CROP  P11 P11_c01.jpg scan_box=414,987,552,1084 size=700x492
2026-12-01 10:41:01 UTC  CROP  P01 P01_c01.jpg scan_box=216,164,323,272 size=694x700
2026-12-01 10:41:01 UTC  CROP  P03 P03_c02.jpg scan_box=1430,342,1661,402 size=700x182 on=page.jpg
2026-12-01 10:41:02 UTC  CROP  P04 P04_c02.jpg scan_box=233,612,583,720 size=700x216
2026-12-01 10:41:02 UTC  CROP  P12 P12_c01.jpg scan_box=788,1487,963,1562 size=700x300
2026-12-01 10:41:03 UTC  CROP  P13 P13_c01.jpg scan_box=559,1595,730,1682 size=700x356
2026-12-01 10:41:03 UTC  CROP  P14 P14_c01.jpg scan_box=891,1598,1103,1673 size=700x248
2026-12-01 10:41:03 UTC  CROP  P15 P15_c01.jpg scan_box=1141,1570,1375,1671 size=700x302
2026-12-01 10:41:04 UTC  CROP  P16 P16_c01.jpg scan_box=1160,1808,1260,1912 size=673x700
2026-12-01 10:41:04 UTC  CROP  P17 P17_c01.jpg scan_box=396,2041,613,2114 size=700x235 on=G05
2026-12-01 10:41:05 UTC  CROP  P17 P17_c02.jpg scan_box=792,2119,1010,2196 size=700x247 on=G05
2026-12-01 10:41:05 UTC  CROP  P17 P17_c03.jpg scan_box=1092,2105,1349,2219 size=700x311 on=G05
2026-12-01 10:41:05 UTC  CROP  P18 P18_c01.jpg scan_box=785,2186,1224,2273 size=700x139
2026-12-01 10:41:06 UTC  CROP  P19 P19_c01.jpg scan_box=531,2248,1493,2350 size=700x74
2026-12-01 10:41:48 UTC  CROP  P03 P03_c03.jpg scan_box=1111,406,1645,478 size=700x94 on=page.jpg
2026-12-01 10:41:49 UTC  CROP  P11 P11_c02.jpg scan_box=458,1023,524,1085 size=700x658
2026-12-01 10:41:49 UTC  CROP  P18 P18_c02.jpg scan_box=1028,2207,1205,2268 size=700x241
2026-12-01 10:41:50 UTC  CROP  P19 P19_c02.jpg scan_box=541,2261,920,2348 size=700x161
2026-12-01 10:42:24 UTC  READINGS  places=19 letters=30 seen_sha256=f998516cbb02bb3e87fb39c8769ed3d788966ec9cb04d309012b7717a315a04d
2026-12-01 10:42:36 UTC  CROP  P03 P03_c04.jpg scan_box=1055,461,1661,526 size=700x75 on=page.jpg
2026-12-01 10:42:36 UTC  CROP  P04 P04_c03.jpg scan_box=252,559,718,615 size=700x84
2026-12-01 10:42:36 UTC  CROP  P04 P04_c04.jpg scan_box=739,547,1476,601 size=700x51
2026-12-01 10:42:37 UTC  CROP  P17 P17_c04.jpg scan_box=928,2041,1273,2120 size=700x160 on=G05
2026-12-01 10:42:37 UTC  CROP  P18 P18_c03.jpg scan_box=792,2205,890,2266 size=700x436
2026-12-01 10:42:38 UTC  CROP  P19 P19_c03.jpg scan_box=1346,2241,1673,2337 size=700x206 on=page.jpg
2026-12-01 10:43:55 UTC  APPLY  places=19 changed=6 page_sha256=baf5e2edcca683af7e8d1cb9f88904aae81d0d3589bf324ebb9eb8d4281446c1 answers_sha256=b75525d44ccb6b347b5548d7cbaef5116842351ed629415df732e67da7504baa unknown_commands=0
2026-12-01 10:43:56 UTC  DONE  all conditions hold
2026-12-01 11:25:16 UTC  DONE  all conditions hold
```

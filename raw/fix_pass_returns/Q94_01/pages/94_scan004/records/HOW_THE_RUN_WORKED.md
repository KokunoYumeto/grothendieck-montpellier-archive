# How the run worked: Q94_01_94_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q94_01_94_004

Page: cote 94, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 12:06:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:28:27 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=25
2026-12-02 11:29:11 UTC  CROP  P05 P05_c01.jpg scan_box=708,533,929,678 size=700x459
2026-12-02 11:29:12 UTC  CROP  P06 P06_c01.jpg scan_box=1516,458,1661,589 size=700x632
2026-12-02 11:29:12 UTC  CROP  P08 P08_c01.jpg scan_box=944,641,1311,741 size=700x191
2026-12-02 11:29:12 UTC  CROP  P12 P12_c01.jpg scan_box=248,979,564,1046 size=700x148
2026-12-02 11:29:12 UTC  CROP  P17 P17_c01.jpg scan_box=250,1366,547,1462 size=700x226
2026-12-02 11:29:12 UTC  CROP  P18 P18_c01.jpg scan_box=627,1458,758,1533 size=700x401
2026-12-02 11:29:12 UTC  CROP  P19 P19_c01.jpg scan_box=927,1444,1242,1548 size=700x231
2026-12-02 11:29:12 UTC  CROP  P20 P20_c01.jpg scan_box=1118,1667,1367,1746 size=700x222 on=G05
2026-12-02 11:29:13 UTC  CROP  P21 P21_c01.jpg scan_box=567,1947,818,2046 size=700x276
2026-12-02 11:29:13 UTC  CROP  P21 P21_c02.jpg scan_box=614,2013,786,2095 size=700x334
2026-12-02 11:29:13 UTC  CROP  P21 P21_c03.jpg scan_box=1125,2010,1313,2095 size=700x316
2026-12-02 11:29:13 UTC  CROP  P22 P22_c01.jpg scan_box=331,1761,409,1823 size=700x556
2026-12-02 11:29:13 UTC  CROP  P23 P23_c01.jpg scan_box=855,1726,1049,1786 size=700x216
2026-12-02 11:29:13 UTC  CROP  P24 P24_c01.jpg scan_box=1300,1731,1654,1830 size=700x196
2026-12-02 11:29:14 UTC  CROP  P25 P25_c01.jpg scan_box=1189,1822,1291,1919 size=700x666
2026-12-02 11:30:01 UTC  READINGS  places=13 letters=26 seen_sha256=509a68b4138fedf8f1606db4cecb8cd15e2d19ae53c46d17df6c15bbce32dcb7
2026-12-02 11:31:04 UTC  CROP  P14 P14_c01.jpg scan_box=1269,994,1413,1078 size=700x408 on=G03
2026-12-02 11:31:57 UTC  APPLY  places=13 changed=2 page_sha256=eaf42daa859b33226c2418fd6c23d6375d322b41341049232ec6b84dd2d40241 answers_sha256=e92005664593db160606d6eea81cb822bc80e06f1687c5f1fce82812022e0349 unknown_commands=0
2026-12-02 11:31:57 UTC  DONE  all conditions hold
2026-12-02 12:06:59 UTC  DONE  all conditions hold
```

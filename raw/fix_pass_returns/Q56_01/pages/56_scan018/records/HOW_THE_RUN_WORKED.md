# How the run worked: Q56_01_56_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q56_01_56_018

Page: cote 56, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 10:19:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| PLAIN | 2 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:45:19 UTC  PLACES  places=15 pictures=7 his=0 placed_by_map=15
2026-12-02 09:46:41 UTC  CROP  P01 P01_c01.jpg scan_box=1581,24,1661,79 size=700x481
2026-12-02 09:46:41 UTC  CROP  P02 P02_c01.jpg scan_box=394,91,763,188 size=700x184
2026-12-02 09:46:41 UTC  CROP  P03 P03_c01.jpg scan_box=258,178,608,260 size=700x164
2026-12-02 09:46:41 UTC  CROP  P04 P04_c01.jpg scan_box=253,288,574,357 size=700x150
2026-12-02 09:46:41 UTC  CROP  P05 P05_c01.jpg scan_box=1414,296,1642,355 size=700x181
2026-12-02 09:46:42 UTC  CROP  P06 P06_c01.jpg scan_box=809,591,924,652 size=700x371
2026-12-02 09:46:42 UTC  CROP  P06 P06_c02.jpg scan_box=260,661,506,735 size=700x211
2026-12-02 09:46:42 UTC  CROP  P07 P07_c01.jpg scan_box=1082,666,1397,738 size=700x160
2026-12-02 09:46:42 UTC  CROP  P08 P08_c01.jpg scan_box=255,962,535,1030 size=700x170
2026-12-02 09:46:42 UTC  CROP  P09 P09_c01.jpg scan_box=1239,1109,1331,1184 size=700x571
2026-12-02 09:46:42 UTC  CROP  P09 P09_c02.jpg scan_box=648,1181,739,1235 size=700x415 on=G05
2026-12-02 09:46:43 UTC  CROP  P10 P10_c01.jpg scan_box=467,1223,561,1304 size=700x603
2026-12-02 09:46:43 UTC  CROP  P10 P10_c02.jpg scan_box=1335,1321,1560,1397 size=700x236
2026-12-02 09:46:43 UTC  CROP  P11 P11_c01.jpg scan_box=1346,1408,1660,1461 size=700x118
2026-12-02 09:46:43 UTC  CROP  P12 P12_c01.jpg scan_box=868,1607,952,1678 size=700x592
2026-12-02 09:46:43 UTC  CROP  P13 P13_c01.jpg scan_box=967,1606,1105,1670 size=700x325
2026-12-02 09:46:43 UTC  CROP  P14 P14_c01.jpg scan_box=255,1761,527,1829 size=700x175
2026-12-02 09:46:44 UTC  CROP  P15 P15_c01.jpg scan_box=883,1909,1002,1973 size=700x376
2026-12-02 09:47:45 UTC  READINGS  places=15 letters=30 seen_sha256=2e001d07dcdbbe7e3daca40c354a26dd46a33a31600ffcb41b799768acab1155
2026-12-02 09:49:44 UTC  CROP  X01 X01_c01.jpg scan_box=1289,208,1584,269 size=700x145 on=G01
2026-12-02 09:49:44 UTC  CROP  X02 X02_c01.jpg scan_box=1376,1902,1519,1974 size=700x352 on=G07
2026-12-02 09:51:14 UTC  APPLY  places=15 changed=9 page_sha256=e3cec65a7f5a1eb0a5e85e10508c60f78b7fba2c821cd7bb90eec8d753104035 answers_sha256=941ae88b11ea2251c6e27e11e38210abbeae0c4f99467e529d4b2081e156aef0 unknown_commands=0
2026-12-02 09:51:14 UTC  DONE  all conditions hold
2026-12-02 10:19:07 UTC  DONE  all conditions hold
```

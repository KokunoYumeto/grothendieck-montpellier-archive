# How the run worked: Q52_02_52_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q52_02_52_010

Page: cote 52, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 09:49:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:24:26 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=26
2026-12-02 09:25:37 UTC  CROP  P01 P01_c01.jpg scan_box=986,230,1105,316 size=700x506
2026-12-02 09:25:37 UTC  CROP  P02 P02_c01.jpg scan_box=302,336,604,439 size=700x239
2026-12-02 09:25:37 UTC  CROP  P06 P06_c01.jpg scan_box=891,621,1570,723 size=700x105
2026-12-02 09:25:37 UTC  CROP  P07 P07_c01.jpg scan_box=596,746,797,833 size=700x303
2026-12-02 09:25:38 UTC  CROP  P08 P08_c01.jpg scan_box=362,948,506,1013 size=700x316
2026-12-02 09:25:38 UTC  CROP  P09 P09_c01.jpg scan_box=1165,923,1523,1003 size=700x156
2026-12-02 09:25:38 UTC  CROP  P10 P10_c01.jpg scan_box=556,1050,675,1116 size=700x388
2026-12-02 09:25:38 UTC  CROP  P11 P11_c01.jpg scan_box=1156,1027,1267,1104 size=700x486
2026-12-02 09:25:38 UTC  CROP  P12 P12_c01.jpg scan_box=441,1107,555,1193 size=700x528
2026-12-02 09:25:38 UTC  CROP  P13 P13_c01.jpg scan_box=698,1111,837,1181 size=700x353
2026-12-02 09:25:39 UTC  CROP  P15 P15_c01.jpg scan_box=1095,1330,1286,1410 size=700x293
2026-12-02 09:25:39 UTC  CROP  P16 P16_c01.jpg scan_box=662,1448,856,1526 size=700x281
2026-12-02 09:25:39 UTC  CROP  P17 P17_c01.jpg scan_box=381,1558,527,1623 size=700x312
2026-12-02 09:25:39 UTC  CROP  P19 P19_c01.jpg scan_box=398,1730,868,1839 size=700x162
2026-12-02 09:25:39 UTC  CROP  P21 P21_c01.jpg scan_box=586,1907,813,1987 size=700x247
2026-12-02 09:25:39 UTC  CROP  P22 P22_c01.jpg scan_box=1203,1884,1356,1947 size=700x288
2026-12-02 09:25:40 UTC  CROP  P23 P23_c01.jpg scan_box=662,1967,921,2041 size=700x200
2026-12-02 09:25:40 UTC  CROP  P24 P24_c01.jpg scan_box=1330,1963,1421,2022 size=700x454
2026-12-02 09:25:40 UTC  CROP  P27 P27_c01.jpg scan_box=19,316,361,567 size=700x514 on=G01
2026-12-02 09:27:01 UTC  READINGS  places=19 letters=37 seen_sha256=ce28a71f7e6b42e24337ead203ea3a5ba99376ad099fe19c60f8475b496757f6
2026-12-02 09:28:37 UTC  CROP  P01 P01_c02.jpg scan_box=260,56,478,152 size=700x308
2026-12-02 09:28:37 UTC  CROP  P27 P27_c02.jpg scan_box=21,466,157,563 size=700x499 on=G01
2026-12-02 09:30:44 UTC  APPLY  places=19 changed=9 page_sha256=c3d8b67c5eeaeb32f8a63c0319e1c48b02aaebacbeb9730e97eab654294f9a6e answers_sha256=0089951aceca1b7f20714d1ddf8a0474ca9b14982b1f3f6e931835f3f4d9aafb unknown_commands=0
2026-12-02 09:30:45 UTC  DONE  all conditions hold
2026-12-02 09:49:58 UTC  DONE  all conditions hold
```

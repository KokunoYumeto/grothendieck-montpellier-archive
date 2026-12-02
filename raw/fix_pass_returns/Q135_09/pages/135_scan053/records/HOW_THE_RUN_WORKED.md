# How the run worked: Q135_09_135_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_09_135_053

Page: cote 135, scan 53. Written by tools/done.py from out/progress.log, 2026-12-02 13:23:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:55:05 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=31
2026-12-02 12:56:32 UTC  CROP  P01 P01_c01.jpg scan_box=1341,212,1430,287 size=700x590
2026-12-02 12:56:32 UTC  CROP  P01 P01_c02.jpg scan_box=1502,224,1602,293 size=700x483
2026-12-02 12:56:33 UTC  CROP  P02 P02_c01.jpg scan_box=901,306,999,363 size=700x407
2026-12-02 12:56:33 UTC  CROP  P03 P03_c01.jpg scan_box=714,599,805,656 size=700x438
2026-12-02 12:56:33 UTC  CROP  P04 P04_c01.jpg scan_box=1582,655,1701,733 size=700x459
2026-12-02 12:56:34 UTC  CROP  P06 P06_c01.jpg scan_box=609,885,810,961 size=700x265
2026-12-02 12:56:34 UTC  CROP  P10 P10_c01.jpg scan_box=367,1128,430,1185 size=700x633
2026-12-02 12:56:34 UTC  CROP  P11 P11_c01.jpg scan_box=365,1202,431,1260 size=700x615
2026-12-02 12:56:34 UTC  CROP  P13 P13_c01.jpg scan_box=369,1277,433,1334 size=700x623
2026-12-02 12:56:35 UTC  CROP  P20 P20_c01.jpg scan_box=392,1640,664,1697 size=700x147
2026-12-02 12:56:35 UTC  CROP  P22 P22_c01.jpg scan_box=1024,1855,1129,1915 size=700x400
2026-12-02 12:56:35 UTC  CROP  P23 P23_c01.jpg scan_box=1252,1911,1672,1999 size=700x147
2026-12-02 12:56:36 UTC  CROP  P25 P25_c01.jpg scan_box=498,2099,591,2163 size=700x482
2026-12-02 12:56:36 UTC  CROP  P26 P26_c01.jpg scan_box=801,2095,896,2163 size=700x501
2026-12-02 12:56:36 UTC  CROP  P27 P27_c01.jpg scan_box=1016,2065,1534,2178 size=700x153
2026-12-02 12:56:36 UTC  CROP  P29 P29_c01.jpg scan_box=617,2172,702,2246 size=700x609
2026-12-02 12:56:37 UTC  CROP  P32 P32_c01.jpg scan_box=1028,498,1506,570 size=700x105 on=G02
2026-12-02 12:56:37 UTC  CROP  P33 P33_c01.jpg scan_box=12,940,208,1178 size=576x700 on=page.jpg
2026-12-02 12:57:27 UTC  CROP  P32 P32_c02.jpg scan_box=728,500,1004,572 size=700x183 on=G02
2026-12-02 12:58:08 UTC  READINGS  places=17 letters=30 seen_sha256=a49d55b7602ed7ce2e1e27e4a7ef6d12350fd0cf31427f67fcdbc9c4408375dc
2026-12-02 13:00:14 UTC  APPLY  places=17 changed=5 page_sha256=56b3ce6ac60eba436f4edbfa3c2222a47aa713d7e9ed0d03629eb070e79d72c1 answers_sha256=a4821e90c4a35a717ab2a8b82e39623b50e89a79f6bec5fbe7e0295627922d7c unknown_commands=0
2026-12-02 13:00:14 UTC  DONE  all conditions hold
2026-12-02 13:23:02 UTC  DONE  all conditions hold
```

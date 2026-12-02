# How the run worked: Q156x4s_02_156-4_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_02_156-4_022

Page: cote 156-4, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 16:03:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:56:41 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=20
2026-12-02 15:58:11 UTC  CROP  P01 P01_c01.jpg scan_box=286,143,708,233 size=700x149
2026-12-02 15:58:11 UTC  CROP  X01 X01_c01.jpg scan_box=433,244,525,316 size=700x548 on=G01
2026-12-02 15:58:11 UTC  CROP  X01 X01_c02.jpg scan_box=667,230,790,326 size=700x546 on=G01
2026-12-02 15:58:11 UTC  CROP  P03 P03_c01.jpg scan_box=1145,319,1359,418 size=700x324
2026-12-02 15:58:11 UTC  CROP  P03 P03_c02.jpg scan_box=855,429,1181,545 size=700x249
2026-12-02 15:58:12 UTC  CROP  P04 P04_c01.jpg scan_box=682,609,826,687 size=700x379
2026-12-02 15:58:12 UTC  CROP  P05 P05_c01.jpg scan_box=510,717,726,813 size=700x311
2026-12-02 15:58:12 UTC  CROP  P05 P05_c02.jpg scan_box=1355,748,1581,922 size=700x539
2026-12-02 15:58:12 UTC  CROP  P06 P06_c01.jpg scan_box=277,888,366,974 size=700x676
2026-12-02 15:58:12 UTC  CROP  P07 P07_c01.jpg scan_box=620,891,757,1011 size=700x613
2026-12-02 15:58:12 UTC  CROP  P08 P08_c01.jpg scan_box=666,1110,1278,1235 size=700x143
2026-12-02 15:58:13 UTC  CROP  P08 P08_c02.jpg scan_box=1188,1207,1427,1372 size=700x483
2026-12-02 15:58:13 UTC  CROP  P11 P11_c01.jpg scan_box=938,1735,1554,1818 size=700x94
2026-12-02 15:58:13 UTC  CROP  P17 P17_c01.jpg scan_box=1000,2156,1154,2246 size=700x409
2026-12-02 15:58:13 UTC  CROP  P19 P19_c01.jpg scan_box=1377,2250,1569,2315 size=700x237
2026-12-02 16:00:39 UTC  READINGS  places=10 letters=12 seen_sha256=c45cda188f0d1d88378245b9780c6ebd567ca25fea4b7f9f00c02207388066a3
2026-12-02 16:03:25 UTC  APPLY  places=10 changed=9 page_sha256=5902c65305a502cd916de469aeaff29351f2680de1fc07c06a19543b3ecaa932 answers_sha256=4b7416cf7a06c78ae3e8ec2be75f35eec6113b7d6818da0f11697fb7486957ce unknown_commands=0
2026-12-02 16:03:25 UTC  DONE  all conditions hold
```

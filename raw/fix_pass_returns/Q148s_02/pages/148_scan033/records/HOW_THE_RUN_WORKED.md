# How the run worked: Q148s_02_148_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q148s_02_148_033

Page: cote 148, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 16:40:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:27:25 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=15
2026-12-02 16:28:34 UTC  CROP  P01 P01_c01.jpg scan_box=55,67,676,450 size=700x432
2026-12-02 16:28:34 UTC  CROP  P01 P01_c02.jpg scan_box=53,444,691,879 size=700x477
2026-12-02 16:28:35 UTC  CROP  P02 P02_c01.jpg scan_box=74,869,499,1020 size=700x249
2026-12-02 16:28:35 UTC  CROP  P04 P04_c01.jpg scan_box=995,277,1296,381 size=700x242
2026-12-02 16:28:36 UTC  CROP  P05 P05_c01.jpg scan_box=798,427,951,512 size=700x389
2026-12-02 16:28:36 UTC  CROP  P06 P06_c01.jpg scan_box=966,423,1172,519 size=700x326
2026-12-02 16:28:37 UTC  CROP  P07 P07_c01.jpg scan_box=1282,413,1415,506 size=700x489
2026-12-02 16:28:37 UTC  CROP  P08 P08_c01.jpg scan_box=1388,421,1546,516 size=700x421
2026-12-02 16:28:37 UTC  CROP  P10 P10_c01.jpg scan_box=787,507,1003,591 size=700x272
2026-12-02 16:28:38 UTC  CROP  P11 P11_c01.jpg scan_box=1043,590,1273,670 size=700x243
2026-12-02 16:28:38 UTC  CROP  P12 P12_c01.jpg scan_box=1436,636,1631,718 size=700x294
2026-12-02 16:28:39 UTC  CROP  P13 P13_c01.jpg scan_box=840,692,1356,959 size=700x362 on=G02
2026-12-02 16:28:39 UTC  CROP  P14 P14_c01.jpg scan_box=849,1005,1163,1114 size=700x243 on=G02
2026-12-02 16:29:06 UTC  CROP  P01 P01_c03.jpg scan_box=194,196,472,271 size=700x189 on=G01
2026-12-02 16:29:06 UTC  CROP  P01 P01_c04.jpg scan_box=121,681,454,775 size=700x198 on=G01
2026-12-02 16:30:36 UTC  READINGS  places=13 letters=15 seen_sha256=fffc11890fd5fae048c0a713613dbea2a22511d44871f1975ca802728c647906
2026-12-02 16:39:02 UTC  APPLY  places=13 changed=11 page_sha256=8b2d3c718a62a90b7bf8846d474b0b41734afbb855cbdd761a5c36ed7d65998a answers_sha256=707bb486a14d4b0fdcd9abe9e7c6fe75d37b697854865436fc12ef8c5c952699 unknown_commands=0
2026-12-02 16:39:02 UTC  DONE  all conditions hold
2026-12-02 16:40:13 UTC  DONE  all conditions hold
```

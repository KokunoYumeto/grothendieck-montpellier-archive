# How the run worked: Q29_10_29_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_10_29_058

Page: cote 29, scan 58. Written by tools/done.py from out/progress.log, 2026-12-03 11:53:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:49:20 UTC  PLACES  places=15 pictures=4 his=1 placed_by_map=14
2026-12-03 11:50:19 UTC  CROP  P01 P01_c01.jpg scan_box=266,64,535,175 size=700x289
2026-12-03 11:50:19 UTC  CROP  P02 P02_c01.jpg scan_box=1235,20,1657,94 size=700x123
2026-12-03 11:50:19 UTC  CROP  P02 P02_c02.jpg scan_box=1371,89,1621,153 size=700x179
2026-12-03 11:50:19 UTC  CROP  P03 P03_c01.jpg scan_box=807,205,1197,322 size=700x210
2026-12-03 11:50:19 UTC  CROP  P03 P03_c02.jpg scan_box=1195,211,1659,317 size=700x160
2026-12-03 11:50:20 UTC  CROP  P04 P04_c01.jpg scan_box=1443,374,1585,462 size=700x434
2026-12-03 11:50:20 UTC  CROP  P05 P05_c01.jpg scan_box=890,474,1080,545 size=700x262
2026-12-03 11:50:20 UTC  CROP  P06 P06_c01.jpg scan_box=1289,458,1663,526 size=700x127
2026-12-03 11:50:20 UTC  CROP  P07 P07_c01.jpg scan_box=1393,531,1657,615 size=700x223
2026-12-03 11:50:20 UTC  CROP  P08 P08_c01.jpg scan_box=500,735,675,845 size=700x440
2026-12-03 11:50:20 UTC  CROP  P09 P09_c01.jpg scan_box=1465,741,1563,813 size=700x514
2026-12-03 11:50:20 UTC  CROP  P11 P11_c01.jpg scan_box=664,1311,777,1410 size=700x613
2026-12-03 11:50:21 UTC  CROP  P12 P12_c01.jpg scan_box=876,1242,1071,1362 size=700x431
2026-12-03 11:50:21 UTC  CROP  P13 P13_c01.jpg scan_box=1293,1448,1398,1516 size=700x453
2026-12-03 11:50:21 UTC  CROP  P14 P14_c01.jpg scan_box=340,1628,688,1743 size=700x231 on=page.jpg
2026-12-03 11:50:21 UTC  CROP  P16 P16_c01.jpg scan_box=237,1188,512,1357 size=700x430 on=page.jpg
2026-12-03 11:51:22 UTC  READINGS  places=15 letters=30 seen_sha256=e564637d71cbbb4da7ef834888a64bc1df20b6af23be00447b088458439333b0
2026-12-03 11:52:25 UTC  CROP  P09 P09_c02.jpg scan_box=368,873,720,973 size=700x199 on=G04
2026-12-03 11:53:38 UTC  APPLY  places=15 changed=8 page_sha256=5fe89c5b33e44648bf31702a6c31b4da3ba59454940788826d942b2679874bcb answers_sha256=8b6e38063d35be164edd052f891a89afbeca0d5c30c0dd48dc0c46d3e8b4146a unknown_commands=0
2026-12-03 11:53:38 UTC  DONE  all conditions hold
2026-12-03 11:53:56 UTC  APPLY  places=15 changed=8 page_sha256=bfc330a6978018cb0e8e6244d2e12e9499330049b9704616f09a7b6a01e01835 answers_sha256=16517d9c9c3746711d35783222ddc334f73b0a23d5ef25f5fb74c8b7d827e6fa unknown_commands=0
2026-12-03 11:53:56 UTC  DONE  all conditions hold
```

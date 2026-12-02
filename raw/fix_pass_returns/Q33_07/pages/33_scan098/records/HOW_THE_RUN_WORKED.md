# How the run worked: Q33_07_33_098

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_07_33_098

Page: cote 33, scan 98. Written by tools/done.py from out/progress.log, 2026-12-02 13:04:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:31:10 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=15
2026-12-02 12:32:23 UTC  CROP  P01 P01_c01.jpg scan_box=208,74,483,189 size=700x293 on=page.jpg
2026-12-02 12:32:23 UTC  CROP  P02 P02_c01.jpg scan_box=1107,73,1466,168 size=700x185
2026-12-02 12:32:24 UTC  CROP  P08 P08_c01.jpg scan_box=234,937,364,1051 size=700x614
2026-12-02 12:32:24 UTC  CROP  P08 P08_c02.jpg scan_box=525,932,682,1018 size=700x383
2026-12-02 12:32:24 UTC  CROP  P08 P08_c03.jpg scan_box=777,930,910,1024 size=700x495
2026-12-02 12:32:24 UTC  CROP  P08 P08_c04.jpg scan_box=332,1132,654,1254 size=700x265
2026-12-02 12:32:24 UTC  CROP  P08 P08_c05.jpg scan_box=962,1141,1321,1253 size=700x218
2026-12-02 12:32:25 UTC  CROP  P09 P09_c01.jpg scan_box=834,1412,1161,1506 size=700x201
2026-12-02 12:32:25 UTC  CROP  P10 P10_c01.jpg scan_box=293,1522,810,1589 size=700x91
2026-12-02 12:32:25 UTC  CROP  P11 P11_c01.jpg scan_box=411,1606,578,1690 size=700x352
2026-12-02 12:32:25 UTC  CROP  P11 P11_c02.jpg scan_box=421,1685,530,1782 size=700x623
2026-12-02 12:32:25 UTC  CROP  P14 P14_c01.jpg scan_box=1163,1762,1287,1868 size=700x598
2026-12-02 12:32:26 UTC  CROP  P15 P15_c01.jpg scan_box=1355,1759,1492,1871 size=700x572
2026-12-02 12:33:37 UTC  READINGS  places=10 letters=20 seen_sha256=8a4d353f553996905a5c30e50909181825174b786ca8f1cff3b0c2631a64f70a
2026-12-02 12:35:17 UTC  APPLY  places=10 changed=6 page_sha256=033825b918bc1d03d0b8a251b6b41d55b5db2d7dad8c5440d1da1e2a734ba335 answers_sha256=c38654ee9647c9846978b2855baae532eae48726e8d8552f35d366171af26117 unknown_commands=0
2026-12-02 12:35:17 UTC  DONE  all conditions hold
2026-12-02 12:57:35 UTC  APPLY  places=10 changed=6 page_sha256=c2c96a84d5513c6a5aa647ef449d790aa007c3be2cfb990a994b845444cfabb8 answers_sha256=24b24705f3b5b4d28c591ef31eda49760d3d36dc377a0f33def41fdcbcb57d6c unknown_commands=0
2026-12-02 12:57:35 UTC  DONE  all conditions hold
2026-12-02 13:04:28 UTC  DONE  all conditions hold
```

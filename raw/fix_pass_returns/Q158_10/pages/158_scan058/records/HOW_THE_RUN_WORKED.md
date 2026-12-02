# How the run worked: Q158_10_158_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_10_158_058

Page: cote 158, scan 58. Written by tools/done.py from out/progress.log, 2026-12-02 13:04:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:44:47 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=14
2026-12-02 12:46:48 UTC  CROP  P01 P01_c01.jpg scan_box=329,68,701,176 size=700x203
2026-12-02 12:46:51 UTC  CROP  X01 X01_c01.jpg scan_box=424,280,750,366 size=700x185 on=G01
2026-12-02 12:46:52 UTC  CROP  P03 P03_c01.jpg scan_box=694,348,781,428 size=700x644
2026-12-02 12:46:53 UTC  CROP  P04 P04_c01.jpg scan_box=771,340,903,417 size=700x408
2026-12-02 12:46:54 UTC  CROP  P05 P05_c01.jpg scan_box=547,466,614,528 size=700x648
2026-12-02 12:46:54 UTC  CROP  P07 P07_c01.jpg scan_box=1232,692,1423,754 size=700x227
2026-12-02 12:46:55 UTC  CROP  P10 P10_c01.jpg scan_box=1095,943,1449,1008 size=700x129
2026-12-02 12:46:55 UTC  CROP  P11 P11_c01.jpg scan_box=261,975,859,1059 size=700x98
2026-12-02 12:46:56 UTC  CROP  P12 P12_c01.jpg scan_box=803,1035,1119,1111 size=700x168
2026-12-02 12:46:56 UTC  CROP  P13 P13_c01.jpg scan_box=1148,1030,1304,1094 size=700x287
2026-12-02 12:46:57 UTC  CROP  P15 P15_c01.jpg scan_box=23,923,316,1337 size=495x700 on=G03
2026-12-02 12:48:28 UTC  READINGS  places=10 letters=20 seen_sha256=7062397b8616bc1cbd70f11f1acb1c343a678483f688bb927b6459910f38942b
2026-12-02 12:49:41 UTC  CROP  P10 P10_c02.jpg scan_box=1341,956,1436,1042 size=700x634
2026-12-02 12:51:14 UTC  APPLY  places=10 changed=4 page_sha256=b3dd21558d184c61b074a9f2648d25970902ef3fda1a9c0131f66b6b4377dafa answers_sha256=82c67a82807172a7f9afe0a1b725d19c25f6975c4d3f471d018f7463f3e14f7b unknown_commands=0
2026-12-02 12:51:14 UTC  DONE  all conditions hold
2026-12-02 13:04:05 UTC  DONE  all conditions hold
```

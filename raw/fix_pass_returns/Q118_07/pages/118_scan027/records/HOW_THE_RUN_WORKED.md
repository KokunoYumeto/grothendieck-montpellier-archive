# How the run worked: Q118_07_118_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_07_118_027

Page: cote 118, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 12:51:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 6 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 10 |

Changed without a close-up: X01 (none (G01 x0.88)).

## The log

```
2026-12-02 12:22:37 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=17
2026-12-02 12:24:46 UTC  CROP  P01 P01_c01.jpg scan_box=1031,87,1294,195 size=700x287
2026-12-02 12:24:46 UTC  CROP  P02 P02_c01.jpg scan_box=250,209,810,332 size=700x154
2026-12-02 12:24:46 UTC  CROP  P03 P03_c01.jpg scan_box=1016,301,1437,406 size=700x175
2026-12-02 12:24:46 UTC  CROP  P04 P04_c01.jpg scan_box=275,451,362,515 size=700x515
2026-12-02 12:24:47 UTC  CROP  P04 P04_c02.jpg scan_box=474,422,784,539 size=700x264
2026-12-02 12:24:47 UTC  CROP  P05 P05_c01.jpg scan_box=249,679,569,800 size=700x265
2026-12-02 12:24:47 UTC  CROP  P07 P07_c01.jpg scan_box=258,783,462,891 size=700x371
2026-12-02 12:24:47 UTC  CROP  P08 P08_c01.jpg scan_box=340,1014,1018,1156 size=700x147
2026-12-02 12:24:48 UTC  CROP  P09 P09_c01.jpg scan_box=669,1094,1311,1217 size=700x134
2026-12-02 12:24:48 UTC  CROP  P11 P11_c01.jpg scan_box=496,1347,664,1468 size=700x504
2026-12-02 12:24:48 UTC  CROP  P12 P12_c01.jpg scan_box=946,1342,1076,1434 size=700x495
2026-12-02 12:24:48 UTC  CROP  P14 P14_c01.jpg scan_box=886,1909,1046,1999 size=700x394
2026-12-02 12:24:49 UTC  CROP  P16 P16_c01.jpg scan_box=1302,1996,1474,2076 size=700x326
2026-12-02 12:24:49 UTC  CROP  P17 P17_c01.jpg scan_box=312,2130,603,2204 size=700x178
2026-12-02 12:24:49 UTC  CROP  P18 P18_c01.jpg scan_box=36,212,433,671 size=605x700
2026-12-02 12:27:26 UTC  CROP  P18 P18_c02.jpg scan_box=16,357,450,707 size=700x565
2026-12-02 12:28:50 UTC  READINGS  places=14 letters=28 seen_sha256=90eee713ce1bc84bd8f697469f9a5b92be9f007e84925681c56be6d23565473e
2026-12-02 12:31:49 UTC  CROP  X02 X02_c01.jpg scan_box=831,880,1046,977 size=700x316 on=G03
2026-12-02 12:31:49 UTC  CROP  X03 X03_c01.jpg scan_box=1403,871,1579,967 size=700x382 on=G03
2026-12-02 12:35:51 UTC  APPLY  places=14 changed=7 page_sha256=21021e3a73171a173602a7a9ba2ebea43628b4b84df5fcb2b91a3a849539ed3f answers_sha256=749b26c1f8298aea9888444081fd4b7b1131abbfee78467feb00a07b54cb4464 unknown_commands=0
2026-12-02 12:35:52 UTC  DONE  all conditions hold
2026-12-02 12:51:45 UTC  DONE  all conditions hold
```

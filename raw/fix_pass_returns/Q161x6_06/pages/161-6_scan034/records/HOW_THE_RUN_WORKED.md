# How the run worked: Q161x6_06_161-6_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x6_06_161-6_034

Page: cote 161-6, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 13:02:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:47:45 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=13
2026-12-02 12:49:32 UTC  CROP  P01 P01_c01.jpg scan_box=727,197,909,263 size=700x254
2026-12-02 12:49:32 UTC  CROP  P02 P02_c01.jpg scan_box=1210,172,1613,296 size=700x215 on=page.jpg
2026-12-02 12:49:32 UTC  CROP  P03 P03_c01.jpg scan_box=863,328,1025,385 size=700x246
2026-12-02 12:49:33 UTC  CROP  P03 P03_c02.jpg scan_box=506,319,725,463 size=700x460
2026-12-02 12:49:33 UTC  CROP  P04 P04_c01.jpg scan_box=252,477,466,640 size=700x533
2026-12-02 12:49:33 UTC  CROP  P04 P04_c02.jpg scan_box=977,477,1330,554 size=700x153
2026-12-02 12:49:33 UTC  CROP  P05 P05_c01.jpg scan_box=1074,688,1233,757 size=700x304
2026-12-02 12:49:33 UTC  CROP  P06 P06_c01.jpg scan_box=729,753,832,832 size=700x537
2026-12-02 12:49:34 UTC  CROP  P07 P07_c01.jpg scan_box=934,847,1212,942 size=700x239
2026-12-02 12:49:34 UTC  CROP  P08 P08_c01.jpg scan_box=360,1021,700,1090 size=700x142
2026-12-02 12:49:34 UTC  CROP  P12 P12_c01.jpg scan_box=408,1285,644,1371 size=700x255
2026-12-02 12:52:59 UTC  READINGS  places=9 letters=18 seen_sha256=9d66c5a29098adc4c080b52d6bad17bf1a2618c10af9a0b88bb60733a181f05d
2026-12-02 12:57:35 UTC  CROP  P01 P01_c02.jpg scan_box=740,212,829,259 size=700x370
2026-12-02 13:00:07 UTC  APPLY  places=9 changed=4 page_sha256=b5446e3dd29fbca70dab2e376c6ef0d17b76735aa20f376e6eb7a789941c3902 answers_sha256=66081fd457520eb80c949219d490bab818d56b9e35e3cb73c2f47501af7f423b unknown_commands=1
2026-12-02 13:00:08 UTC  DONE  all conditions hold
2026-12-02 13:00:50 UTC  APPLY  places=9 changed=4 page_sha256=ececa005b320b9ace81965741197431516e5fc933bb90998595470049df909c3 answers_sha256=259cce79f489b012177ee74b907fe538a0bc58aa1214a5643cd3262640d4dc73 unknown_commands=0
2026-12-02 13:00:50 UTC  DONE  all conditions hold
2026-12-02 13:02:27 UTC  DONE  all conditions hold
```

# How the run worked: Q67_02_67_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_02_67_014

Page: cote 67, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 13:05:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 4 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:50:29 UTC  PLACES  places=13 pictures=2 his=0 placed_by_map=15
2026-12-02 12:52:42 UTC  CROP  P01 P01_c01.jpg scan_box=1265,63,1385,127 size=700x373
2026-12-02 12:52:42 UTC  CROP  P02 P02_c01.jpg scan_box=1094,111,1281,169 size=700x217
2026-12-02 12:52:42 UTC  CROP  P03 P03_c01.jpg scan_box=1093,150,1279,218 size=700x256
2026-12-02 12:52:43 UTC  CROP  P04 P04_c01.jpg scan_box=221,935,602,1011 size=700x140
2026-12-02 12:52:43 UTC  CROP  P05 P05_c01.jpg scan_box=685,887,1021,988 size=700x210
2026-12-02 12:52:43 UTC  CROP  P06 P06_c01.jpg scan_box=706,939,1023,1039 size=700x221
2026-12-02 12:52:43 UTC  CROP  P08 P08_c01.jpg scan_box=1392,842,1584,907 size=700x237
2026-12-02 12:52:43 UTC  CROP  P08 P08_c02.jpg scan_box=1010,840,1312,911 size=700x165
2026-12-02 12:52:44 UTC  CROP  P09 P09_c01.jpg scan_box=864,801,979,857 size=700x341
2026-12-02 12:52:44 UTC  CROP  P10 P10_c01.jpg scan_box=666,853,800,924 size=700x371
2026-12-02 12:52:44 UTC  CROP  P11 P11_c01.jpg scan_box=645,807,778,864 size=700x300
2026-12-02 12:52:44 UTC  CROP  P12 P12_c01.jpg scan_box=561,707,787,797 size=700x279 on=page.jpg
2026-12-02 12:52:44 UTC  CROP  P15 P15_c01.jpg scan_box=320,1028,393,1075 size=700x451
2026-12-02 12:52:45 UTC  CROP  P16 P16_c01.jpg scan_box=1255,1039,1385,1131 size=700x495 on=G02
2026-12-02 12:54:01 UTC  CROP  P10 P10_c02.jpg scan_box=729,852,804,920 size=700x635
2026-12-02 12:54:47 UTC  READINGS  places=13 letters=25 seen_sha256=8aabd17ca63e7e9fcda3df8bb2b63e35deda49ae4f37029fbaa1dff9663165fa
2026-12-02 12:57:22 UTC  CROP  X01 X01_c01.jpg scan_box=985,194,1096,236 size=700x265 on=G01
2026-12-02 13:00:06 UTC  APPLY  places=13 changed=3 page_sha256=025f317f23d8f9ed62d2061a3c751f29fcf5f0774c1cd20b5369a454232b2c32 answers_sha256=84883dfb9649c45f8b6f2f8f411e0aa8d9a758e2acc2c3869b4f641a07ec8c98 unknown_commands=0
2026-12-02 13:00:06 UTC  DONE  all conditions hold
2026-12-02 13:02:55 UTC  APPLY  places=13 changed=3 page_sha256=025f317f23d8f9ed62d2061a3c751f29fcf5f0774c1cd20b5369a454232b2c32 answers_sha256=55cbad722a37c6c5e519280396347770af1d727c04f6e1dd1b8f5052258e6cf5 unknown_commands=0
2026-12-02 13:02:55 UTC  DONE  all conditions hold
2026-12-02 13:05:00 UTC  DONE  all conditions hold
```

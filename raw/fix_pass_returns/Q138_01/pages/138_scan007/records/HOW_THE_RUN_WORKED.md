# How the run worked: Q138_01_138_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_01_138_007

Page: cote 138, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 13:21:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:38:04 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=21
2026-12-02 12:39:27 UTC  CROP  P01 P01_c01.jpg scan_box=300,66,466,140 size=700x312
2026-12-02 12:39:27 UTC  CROP  P02 P02_c01.jpg scan_box=554,137,934,309 size=700x317
2026-12-02 12:39:27 UTC  CROP  P05 P05_c01.jpg scan_box=1481,249,1642,326 size=700x335 on=G01
2026-12-02 12:39:28 UTC  CROP  P08 P08_c01.jpg scan_box=483,771,1086,943 size=700x200
2026-12-02 12:39:28 UTC  CROP  P12 P12_c01.jpg scan_box=321,1272,460,1417 size=671x700
2026-12-02 12:39:29 UTC  CROP  P15 P15_c01.jpg scan_box=321,1555,450,1666 size=700x602
2026-12-02 12:39:29 UTC  CROP  P16 P16_c01.jpg scan_box=969,1670,1232,1786 size=700x309
2026-12-02 12:39:29 UTC  CROP  P17 P17_c01.jpg scan_box=611,1776,833,1886 size=700x347
2026-12-02 12:39:30 UTC  CROP  P18 P18_c01.jpg scan_box=308,1917,496,2003 size=700x320
2026-12-02 12:39:30 UTC  CROP  P19 P19_c01.jpg scan_box=892,1851,1265,1984 size=700x250
2026-12-02 12:39:31 UTC  CROP  P20 P20_c01.jpg scan_box=306,2056,455,2163 size=700x503
2026-12-02 12:39:31 UTC  CROP  P21 P21_c01.jpg scan_box=1038,2156,1584,2336 size=700x231
2026-12-02 12:39:32 UTC  CROP  P22 P22_c01.jpg scan_box=1303,442,1678,681 size=700x446 on=page.jpg
2026-12-02 12:39:32 UTC  CROP  P22 P22_c02.jpg scan_box=1307,641,1678,809 size=700x317 on=page.jpg
2026-12-02 12:39:33 UTC  CROP  P22 P22_c03.jpg scan_box=1251,781,1678,960 size=700x293 on=page.jpg
2026-12-02 12:41:16 UTC  READINGS  places=14 letters=27 seen_sha256=b41c98d97897deb5939b861215cbc376d8b88fc1ed7102d552db70a49ba5c8b7
2026-12-02 12:43:40 UTC  CROP  P22 P22_c04.jpg scan_box=1440,732,1656,793 size=700x198 on=G02
2026-12-02 12:43:40 UTC  CROP  X01 X01_c01.jpg scan_box=300,1055,467,1179 size=700x520 on=G03
2026-12-02 12:46:28 UTC  APPLY  places=14 changed=8 page_sha256=f5c13cb6b7602a321aa83b7684317e3e0080794b1052611d7a46a49b0474a038 answers_sha256=f3938bbbbb1bbdce3c2f44fdb717a2a37286694d70d65616e3bbc8466f1dc249 unknown_commands=0
2026-12-02 12:46:28 UTC  DONE  all conditions hold
2026-12-02 13:21:36 UTC  DONE  all conditions hold
```

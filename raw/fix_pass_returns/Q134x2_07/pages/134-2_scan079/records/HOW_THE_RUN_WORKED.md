# How the run worked: Q134x2_07_134-2_079

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_07_134-2_079

Page: cote 134-2, scan 79. Written by tools/done.py from out/progress.log, 2026-12-02 19:55:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:40:38 UTC  PLACES  places=13 pictures=9 his=0 placed_by_map=41
2026-12-02 19:41:47 UTC  CROP  P02 P02_c01.jpg scan_box=193,286,266,356 size=700x671
2026-12-02 19:41:49 UTC  CROP  P09 P09_c01.jpg scan_box=300,411,390,467 size=700x436
2026-12-02 19:41:52 UTC  CROP  P11 P11_c01.jpg scan_box=1579,407,1677,465 size=700x414
2026-12-02 19:41:54 UTC  CROP  P15 P15_c01.jpg scan_box=1084,534,1250,589 size=700x232
2026-12-02 19:41:54 UTC  CROP  P17 P17_c01.jpg scan_box=197,724,299,784 size=700x412
2026-12-02 19:41:55 UTC  CROP  P18 P18_c01.jpg scan_box=199,787,274,854 size=700x625
2026-12-02 19:41:56 UTC  CROP  P23 P23_c01.jpg scan_box=1542,1146,1679,1205 size=700x301
2026-12-02 19:41:56 UTC  CROP  P28 P28_c01.jpg scan_box=1050,1519,1184,1576 size=700x298
2026-12-02 19:41:57 UTC  CROP  P30 P30_c01.jpg scan_box=823,1632,949,1690 size=700x322
2026-12-02 19:41:57 UTC  CROP  P31 P31_c01.jpg scan_box=1228,1615,1316,1684 size=700x549
2026-12-02 19:41:57 UTC  CROP  P38 P38_c01.jpg scan_box=451,1993,516,2073 size=569x700
2026-12-02 19:41:58 UTC  CROP  P39 P39_c01.jpg scan_box=740,2002,811,2066 size=700x631
2026-12-02 19:41:58 UTC  CROP  P40 P40_c01.jpg scan_box=756,2008,796,2059 size=549x700
2026-12-02 19:46:05 UTC  READINGS  places=13 letters=13 seen_sha256=cfd26cb19f2dc9c60314167550d002d19e20a3982c722143eedd1fea29a31f54
2026-12-02 19:49:02 UTC  CROP  X01 X01_c01.jpg scan_box=185,150,635,292 size=700x221 on=G01
2026-12-02 19:49:02 UTC  CROP  P33 P33_c01.jpg scan_box=903,1808,973,1875 size=700x670 on=G08
2026-12-02 19:52:38 UTC  CROP  X03 X03_c01.jpg scan_box=913,1817,972,1875 size=700x688 on=G08
2026-12-02 19:54:32 UTC  APPLY  places=13 changed=14 page_sha256=964d302f174d0c4a472eb950b45e12ac88b4b6a0710f0aeaf6b69009f7102e56 answers_sha256=0f0563b86e5c030b19b8baf1778dc1637ea167618fdbd981e8efe12e59cd62d7 unknown_commands=0
2026-12-02 19:54:32 UTC  DONE  all conditions hold
2026-12-02 19:55:11 UTC  DONE  all conditions hold
```

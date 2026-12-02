# How the run worked: Q12s_10_12_145

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_10_12_145

Page: cote 12, scan 145. Written by tools/done.py from out/progress.log, 2026-12-02 16:30:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:58:48 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=17
2026-12-02 16:00:12 UTC  CROP  P01 P01_c01.jpg scan_box=1379,440,1531,518 size=700x359
2026-12-02 16:00:12 UTC  CROP  P02 P02_c01.jpg scan_box=720,597,849,698 size=700x548
2026-12-02 16:00:13 UTC  CROP  P03 P03_c01.jpg scan_box=502,708,717,806 size=700x319
2026-12-02 16:00:13 UTC  CROP  P05 P05_c01.jpg scan_box=1373,693,1690,776 size=700x183
2026-12-02 16:00:13 UTC  CROP  P06 P06_c01.jpg scan_box=219,947,883,1048 size=700x106
2026-12-02 16:00:13 UTC  CROP  P09 P09_c01.jpg scan_box=429,1264,549,1346 size=700x478
2026-12-02 16:00:13 UTC  CROP  P10 P10_c01.jpg scan_box=1157,1213,1288,1308 size=700x508
2026-12-02 16:00:13 UTC  CROP  P11 P11_c01.jpg scan_box=1213,1302,1327,1394 size=700x565
2026-12-02 16:00:14 UTC  CROP  P17 P17_c01.jpg scan_box=1263,1936,1343,2028 size=609x700
2026-12-02 16:00:14 UTC  CROP  P24 P24_c01.jpg scan_box=3,610,325,853 size=700x528 on=G01
2026-12-02 16:02:07 UTC  READINGS  places=10 letters=11 seen_sha256=6d2ba709bc7643678a2197c489e5e28e147ece1c16927ea2deed3a4504d600cd
2026-12-02 16:03:08 UTC  CROP  X01 X01_c01.jpg scan_box=549,42,1183,176 size=700x148 on=page.jpg
2026-12-02 16:03:08 UTC  CROP  P02 P02_c02.jpg scan_box=235,623,464,730 size=700x327 on=G01
2026-12-02 16:04:54 UTC  CROP  P08 P08_c01.jpg scan_box=1063,1079,1302,1185 size=700x310 on=G02
2026-12-02 16:24:22 UTC  APPLY  places=10 changed=8 page_sha256=1e972c975e38406160289f88669fc11d5349afbcabc0357964abc978483a5909 answers_sha256=af62117bed2e98659025db7ef6f74ecdbc57e2545487e4f7a76627c989420b9b unknown_commands=0
2026-12-02 16:24:23 UTC  DONE  all conditions hold
2026-12-02 16:30:07 UTC  DONE  all conditions hold
```

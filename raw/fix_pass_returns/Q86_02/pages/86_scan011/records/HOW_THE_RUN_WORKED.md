# How the run worked: Q86_02_86_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q86_02_86_011

Page: cote 86, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 09:44:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:19:38 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=11
2026-12-02 09:20:35 UTC  CROP  P01 P01_c01.jpg scan_box=800,49,1399,153 size=700x122
2026-12-02 09:20:35 UTC  CROP  P02 P02_c01.jpg scan_box=291,107,390,220 size=613x700
2026-12-02 09:20:35 UTC  CROP  P03 P03_c01.jpg scan_box=535,146,745,227 size=700x270
2026-12-02 09:20:35 UTC  CROP  P04 P04_c01.jpg scan_box=731,157,814,227 size=700x590
2026-12-02 09:20:36 UTC  CROP  P05 P05_c01.jpg scan_box=1199,197,1548,280 size=700x166
2026-12-02 09:20:36 UTC  CROP  P06 P06_c01.jpg scan_box=585,224,1290,344 size=700x119
2026-12-02 09:20:36 UTC  CROP  P07 P07_c01.jpg scan_box=394,405,590,512 size=700x382
2026-12-02 09:20:36 UTC  CROP  P08 P08_c01.jpg scan_box=700,1072,837,1206 size=700x685
2026-12-02 09:20:36 UTC  CROP  P09 P09_c01.jpg scan_box=1367,1258,1667,1392 size=700x313
2026-12-02 09:20:36 UTC  CROP  P10 P10_c01.jpg scan_box=239,1603,511,1705 size=700x262
2026-12-02 09:20:36 UTC  CROP  P10 P10_c02.jpg scan_box=508,1606,955,1695 size=700x139
2026-12-02 09:20:37 UTC  CROP  P11 P11_c01.jpg scan_box=249,2137,533,2226 size=700x219
2026-12-02 09:21:56 UTC  READINGS  places=11 letters=22 seen_sha256=3febdf73812f56099f9ccce058b3ae1985cd948321eb86af71717e4c7762a75a
2026-12-02 09:22:20 UTC  CROP  P01 P01_c02.jpg scan_box=421,49,711,114 size=700x157
2026-12-02 09:22:20 UTC  CROP  P06 P06_c02.jpg scan_box=761,221,845,284 size=700x525
2026-12-02 09:22:20 UTC  CROP  P08 P08_c02.jpg scan_box=564,1055,697,1144 size=700x468
2026-12-02 09:24:40 UTC  APPLY  places=11 changed=3 page_sha256=ca6380f55a420b4438b76bc48d928daa147458c0c21869a8017250c558938716 answers_sha256=110ac96fdd439132c8b93f509c664bcb6ada7b5cb27bfeecef5c14c2fd165343 unknown_commands=0
2026-12-02 09:24:40 UTC  DONE  all conditions hold
2026-12-02 09:44:58 UTC  DONE  all conditions hold
```

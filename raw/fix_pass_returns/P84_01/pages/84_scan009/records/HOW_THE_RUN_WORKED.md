# How the run worked: P84_01_84_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_01_84_009

Page: cote 84, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 08:26:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:16:56 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=24
2026-12-02 08:17:55 UTC  CROP  P02 P02_c01.jpg scan_box=794,397,1081,469 size=700x176 on=G02
2026-12-02 08:17:55 UTC  CROP  P06 P06_c01.jpg scan_box=1168,817,1562,921 size=700x185
2026-12-02 08:17:55 UTC  CROP  P07 P07_c01.jpg scan_box=570,1011,650,1074 size=700x551
2026-12-02 08:17:55 UTC  CROP  P10 P10_c01.jpg scan_box=155,1584,279,1658 size=700x418
2026-12-02 08:17:55 UTC  CROP  P11 P11_c01.jpg scan_box=392,1552,458,1631 size=585x700
2026-12-02 08:17:55 UTC  CROP  P11 P11_c02.jpg scan_box=821,259,883,313 size=700x610 on=G01
2026-12-02 08:17:55 UTC  CROP  P13 P13_c01.jpg scan_box=742,1742,881,1820 size=700x393
2026-12-02 08:17:56 UTC  CROP  P15 P15_c01.jpg scan_box=237,1901,546,1995 size=700x213
2026-12-02 08:17:56 UTC  CROP  P16 P16_c01.jpg scan_box=619,1879,735,1956 size=700x465
2026-12-02 08:17:56 UTC  CROP  P17 P17_c01.jpg scan_box=1509,1796,1614,1875 size=700x527
2026-12-02 08:17:56 UTC  CROP  P18 P18_c01.jpg scan_box=560,1929,867,2056 size=700x290
2026-12-02 08:17:56 UTC  CROP  P21 P21_c01.jpg scan_box=431,2156,687,2234 size=700x213
2026-12-02 08:17:56 UTC  CROP  P21 P21_c02.jpg scan_box=791,2104,1193,2208 size=700x181
2026-12-02 08:17:57 UTC  CROP  P22 P22_c01.jpg scan_box=935,2204,1024,2283 size=700x621
2026-12-02 08:17:57 UTC  CROP  P24 P24_c01.jpg scan_box=1141,2174,1548,2277 size=700x177
2026-12-02 08:18:51 UTC  READINGS  places=12 letters=23 seen_sha256=fd70606c7e86bfbdaba489eb75639744f69118a8d0c10554104951e8d62f3c30
2026-12-02 08:22:26 UTC  APPLY-STOPPED  out/extra.tsv, row 1: the text under `before` stands 0 times in sealed/base.tex; give a stretch that stands there once, copied exactly (a word or two beside it as they stand, in both columns).
2026-12-02 08:23:00 UTC  APPLY  places=12 changed=4 page_sha256=fc1f2ae5dd26de90d9bb770a5502faf4548ff6c52f2e0da809cf77f47061cc2f answers_sha256=2a7ffd91bc2cc201121c5bfe9017e8d24bf29b15e3e4a8568f074f1dbdaad821 unknown_commands=0
2026-12-02 08:23:00 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:23:49 UTC  CROP  X01 X01_c01.jpg scan_box=1523,2187,1605,2248 size=700x521 on=G04
2026-12-02 08:24:40 UTC  APPLY  places=12 changed=4 page_sha256=fc1f2ae5dd26de90d9bb770a5502faf4548ff6c52f2e0da809cf77f47061cc2f answers_sha256=2a7ffd91bc2cc201121c5bfe9017e8d24bf29b15e3e4a8568f074f1dbdaad821 unknown_commands=0
2026-12-02 08:24:40 UTC  DONE  all conditions hold
2026-12-02 08:26:36 UTC  DONE  all conditions hold
```

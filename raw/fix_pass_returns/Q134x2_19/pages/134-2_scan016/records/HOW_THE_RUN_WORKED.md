# How the run worked: Q134x2_19_134-2_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_19_134-2_016

Page: cote 134-2, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 13:24:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:00:24 UTC  PLACES  places=10 pictures=9 his=0 placed_by_map=19
2026-12-02 13:01:43 UTC  CROP  P07 P07_c01.jpg scan_box=1404,1319,1468,1375 size=700x612
2026-12-02 13:01:43 UTC  CROP  X01 X01_c01.jpg scan_box=492,1007,550,1076 size=588x700 on=G01
2026-12-02 13:01:44 UTC  CROP  P02 P02_c01.jpg scan_box=740,1188,836,1243 size=700x401
2026-12-02 13:01:44 UTC  CROP  P03 P03_c01.jpg scan_box=1033,1184,1229,1241 size=700x204
2026-12-02 13:01:44 UTC  CROP  P05 P05_c01.jpg scan_box=292,1246,445,1299 size=700x242
2026-12-02 13:01:44 UTC  CROP  P06 P06_c01.jpg scan_box=1638,1245,1678,1307 size=452x700
2026-12-02 13:01:45 UTC  CROP  P08 P08_c01.jpg scan_box=1066,1624,1128,1672 size=700x542
2026-12-02 13:01:45 UTC  CROP  P11 P11_c01.jpg scan_box=298,1787,457,1846 size=700x260
2026-12-02 13:01:45 UTC  CROP  P18 P18_c01.jpg scan_box=1028,2473,1127,2531 size=700x410
2026-12-02 13:01:45 UTC  CROP  P19 P19_c01.jpg scan_box=1569,2797,1673,2864 size=700x451
2026-12-02 13:01:46 UTC  CROP  P20 P20_c01.jpg scan_box=121,830,208,912 size=700x660 on=page.jpg
2026-12-02 13:02:58 UTC  READINGS  places=10 letters=10 seen_sha256=e4c69a39c48993fcf6ef020929ae3cc82043420a05b6765ac835138826aa88a1
2026-12-02 13:04:55 UTC  CROP  X02 X02_c01.jpg scan_box=492,699,1115,830 size=700x147 on=page.jpg
2026-12-02 13:07:50 UTC  CROP  P14 P14_c01.jpg scan_box=277,2106,641,2161 size=700x106 on=G07
2026-12-02 13:08:45 UTC  APPLY  places=10 changed=12 page_sha256=f2f5873aa9aedac3d59fcde2d115df2682582be8a7ebb724670e70dd517ed294 answers_sha256=e1f49ba6005f7824bf07be5a816ea15c0426c09d585c7b74ba536e93776191f4 unknown_commands=0
2026-12-02 13:08:45 UTC  DONE  all conditions hold
2026-12-02 13:24:50 UTC  DONE  all conditions hold
```

# How the run worked: Q1_37_1_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_37_1_011

Page: cote 1, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 09:13:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:44:54 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=13
2026-12-02 08:46:42 UTC  CROP  P01 P01_c01.jpg scan_box=593,5,1161,69 size=700x79
2026-12-02 08:46:42 UTC  CROP  P02 P02_c01.jpg scan_box=980,138,1530,212 size=700x94
2026-12-02 08:46:42 UTC  CROP  P03 P03_c01.jpg scan_box=192,201,426,279 size=700x233
2026-12-02 08:46:42 UTC  CROP  P05 P05_c01.jpg scan_box=1524,203,1736,304 size=700x333
2026-12-02 08:46:42 UTC  CROP  P08 P08_c01.jpg scan_box=473,580,741,663 size=700x217
2026-12-02 08:46:42 UTC  CROP  P09 P09_c01.jpg scan_box=622,611,822,662 size=700x178
2026-12-02 08:46:42 UTC  CROP  P11 P11_c01.jpg scan_box=1111,690,1401,763 size=700x176
2026-12-02 08:46:43 UTC  CROP  P13 P13_c01.jpg scan_box=240,948,380,1042 size=700x470
2026-12-02 08:47:04 UTC  CROP  P01 P01_c02.jpg scan_box=77,8,625,69 size=700x78 on=page.jpg
2026-12-02 08:47:45 UTC  READINGS  places=8 letters=16 seen_sha256=d72b5210ad261407528df2636a53c983b0d355ba608c9db1f8aa028abe1af2b3
2026-12-02 08:48:54 UTC  CROP  P09 P09_c02.jpg scan_box=231,560,285,838 size=136x700 on=G03
2026-12-02 08:49:49 UTC  APPLY  places=8 changed=4 page_sha256=dfa64880fddc8c3c66f85497a24b1db6e493ed929fd17dd88da29dbf5be266fc answers_sha256=a18f9cbbb5b689e356e619364fbc8100e1c798443aa274cd9dadc3da9b1bf0a9 unknown_commands=0
2026-12-02 08:49:50 UTC  DONE  all conditions hold
2026-12-02 09:13:43 UTC  DONE  all conditions hold
```

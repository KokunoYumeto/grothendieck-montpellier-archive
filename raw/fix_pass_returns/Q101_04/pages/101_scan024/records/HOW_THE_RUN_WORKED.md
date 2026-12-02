# How the run worked: Q101_04_101_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_04_101_024

Page: cote 101, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:44:29 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=22
2026-12-02 11:45:31 UTC  CROP  P01 P01_c01.jpg scan_box=525,153,719,226 size=700x263
2026-12-02 11:45:31 UTC  CROP  P01 P01_c02.jpg scan_box=726,153,953,219 size=700x204
2026-12-02 11:45:32 UTC  CROP  P04 P04_c01.jpg scan_box=1308,337,1444,437 size=700x515
2026-12-02 11:45:32 UTC  CROP  P06 P06_c01.jpg scan_box=754,548,865,621 size=700x460
2026-12-02 11:45:32 UTC  CROP  P07 P07_c01.jpg scan_box=1377,540,1680,620 size=700x185
2026-12-02 11:45:32 UTC  CROP  P09 P09_c01.jpg scan_box=997,678,1302,780 size=700x234
2026-12-02 11:45:32 UTC  CROP  P10 P10_c01.jpg scan_box=512,741,964,799 size=700x90
2026-12-02 11:45:33 UTC  CROP  P10 P10_c02.jpg scan_box=664,775,1242,854 size=700x96
2026-12-02 11:45:33 UTC  CROP  P10 P10_c03.jpg scan_box=307,870,1111,930 size=700x52
2026-12-02 11:45:33 UTC  CROP  P11 P11_c01.jpg scan_box=493,931,580,1001 size=700x563
2026-12-02 11:45:33 UTC  CROP  P12 P12_c01.jpg scan_box=1516,994,1705,1057 size=700x233
2026-12-02 11:45:34 UTC  CROP  P14 P14_c01.jpg scan_box=985,1454,1067,1525 size=700x606
2026-12-02 11:45:34 UTC  CROP  P16 P16_c01.jpg scan_box=758,1589,1020,1697 size=700x289
2026-12-02 11:45:34 UTC  CROP  P16 P16_c02.jpg scan_box=1452,1584,1660,1709 size=700x421
2026-12-02 11:45:34 UTC  CROP  P17 P17_c01.jpg scan_box=393,1689,512,1767 size=700x459
2026-12-02 11:45:34 UTC  CROP  P18 P18_c01.jpg scan_box=514,1793,587,1863 size=700x671
2026-12-02 11:45:34 UTC  CROP  P20 P20_c01.jpg scan_box=434,2136,688,2201 size=700x179
2026-12-02 11:45:35 UTC  CROP  P21 P21_c01.jpg scan_box=825,2129,933,2198 size=700x447
2026-12-02 11:45:35 UTC  CROP  P22 P22_c01.jpg scan_box=973,2136,1393,2200 size=700x107
2026-12-02 11:47:12 UTC  READINGS  places=15 letters=29 seen_sha256=5edc245615aa94c879e3f89a46ea85269cee166f431dce8dca911f87b47d07c9
2026-12-02 11:49:51 UTC  APPLY  places=15 changed=12 page_sha256=be3bb6ead0272d81a8659f18bdfd820e83751eb7674ee07f10a334153f924322 answers_sha256=740590777196bfcb17be1f0f6b2c181af6a2605408b508856c26176307588dd7 unknown_commands=0
2026-12-02 11:49:52 UTC  DONE  all conditions hold
2026-12-02 12:03:40 UTC  APPLY  places=15 changed=12 page_sha256=ae800fcabae4cf9b0c5b3717f4e95fc650ef71c176a6936a998a1edb8e3fb1c5 answers_sha256=91e0d49123cfc4b34b177ebe8ffd727c57459571eb048fe0ea3ac0a2ed192081 unknown_commands=0
2026-12-02 12:03:41 UTC  DONE  all conditions hold
2026-12-02 12:05:48 UTC  DONE  all conditions hold
```

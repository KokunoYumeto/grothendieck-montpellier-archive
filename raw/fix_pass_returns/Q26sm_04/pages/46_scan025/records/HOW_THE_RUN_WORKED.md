# How the run worked: Q26sm_04_46_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q26sm_04_46_025

Page: cote 46, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 16:34:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:29:34 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=33
2026-12-02 16:30:04 UTC  CROP  P07 P07_c01.jpg scan_box=359,542,453,635 size=700x693
2026-12-02 16:30:04 UTC  CROP  P08 P08_c01.jpg scan_box=1092,541,1211,637 size=700x565
2026-12-02 16:30:04 UTC  CROP  P08 P08_c02.jpg scan_box=1258,543,1385,649 size=700x584
2026-12-02 16:30:04 UTC  CROP  P09 P09_c01.jpg scan_box=341,638,443,726 size=700x604
2026-12-02 16:30:04 UTC  CROP  P10 P10_c01.jpg scan_box=537,655,610,736 size=631x700
2026-12-02 16:30:04 UTC  CROP  P11 P11_c01.jpg scan_box=1282,652,1357,731 size=665x700
2026-12-02 16:30:05 UTC  CROP  P12 P12_c01.jpg scan_box=1001,731,1189,831 size=700x372
2026-12-02 16:30:05 UTC  CROP  P13 P13_c01.jpg scan_box=1287,738,1369,838 size=574x700
2026-12-02 16:30:05 UTC  CROP  P14 P14_c01.jpg scan_box=673,853,790,938 size=700x509
2026-12-02 16:30:05 UTC  CROP  P15 P15_c01.jpg scan_box=253,947,354,1030 size=700x575
2026-12-02 16:30:05 UTC  CROP  P18 P18_c01.jpg scan_box=1402,1046,1657,1127 size=700x222
2026-12-02 16:30:05 UTC  CROP  P22 P22_c01.jpg scan_box=342,1251,557,1332 size=700x264
2026-12-02 16:31:19 UTC  READINGS  places=11 letters=20 seen_sha256=76b16978e13fc3538be319d9ee3ec9b761091bf34f80fbb5655cdd79163d4b9b
2026-12-02 16:31:52 UTC  CROP  P29 P29_c01.jpg scan_box=451,1666,548,1755 size=700x642 on=G03
2026-12-02 16:31:52 UTC  CROP  X01 X01_c01.jpg scan_box=1524,1152,1650,1225 size=700x406 on=G02
2026-12-02 16:34:22 UTC  APPLY  places=11 changed=1 page_sha256=89cfad7b2fecf3a11bf8efeed43d4b75c909e7f37485ad06e199f670c0ea8f10 answers_sha256=eaebe523dc078bf99bee54613da0a6e85e3e9cd0a0578ac3db96b8544368b8a7 unknown_commands=0
2026-12-02 16:34:22 UTC  DONE  all conditions hold
2026-12-02 16:34:55 UTC  DONE  all conditions hold
```

# How the run worked: Q34_05_34_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_05_34_010

Page: cote 34, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 12:52:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:11:50 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=20
2026-12-02 12:13:10 UTC  CROP  P01 P01_c01.jpg scan_box=1604,28,1649,82 size=583x700
2026-12-02 12:13:11 UTC  CROP  P02 P02_c01.jpg scan_box=776,79,883,156 size=700x504
2026-12-02 12:13:11 UTC  CROP  P04 P04_c01.jpg scan_box=660,156,857,218 size=700x220
2026-12-02 12:13:11 UTC  CROP  P08 P08_c01.jpg scan_box=589,750,793,816 size=700x226
2026-12-02 12:13:11 UTC  CROP  P10 P10_c01.jpg scan_box=748,915,1117,1037 size=700x231
2026-12-02 12:13:12 UTC  CROP  P10 P10_c02.jpg scan_box=1156,915,1657,1035 size=700x168
2026-12-02 12:13:12 UTC  CROP  P11 P11_c01.jpg scan_box=1308,1250,1644,1332 size=700x171
2026-12-02 12:13:12 UTC  CROP  P14 P14_c01.jpg scan_box=249,1637,959,1713 size=700x75
2026-12-02 12:13:12 UTC  CROP  P15 P15_c01.jpg scan_box=271,1693,763,1749 size=700x80
2026-12-02 12:13:12 UTC  CROP  P16 P16_c01.jpg scan_box=994,1726,1349,1800 size=700x146
2026-12-02 12:13:13 UTC  CROP  P20 P20_c01.jpg scan_box=279,2013,578,2107 size=700x220
2026-12-02 12:14:24 UTC  READINGS  places=11 letters=21 seen_sha256=5640f3441a131b358d1ff4b378a39d97cca7dd004ab0c1e50bac730ef21e323b
2026-12-02 12:15:32 UTC  CROP  P02 P02_c02.jpg scan_box=225,64,757,151 size=700x114
2026-12-02 12:17:33 UTC  APPLY  places=11 changed=3 page_sha256=6cf461ef669f588fb25b6d38665a61b1d79f9ee2b44844cd8e24ce1aeb3e0d66 answers_sha256=f197cdbdef9e56e3f3a12e75c9d29f44d2cca9ddffae9f1e0006034f2506963a unknown_commands=0
2026-12-02 12:17:33 UTC  DONE  all conditions hold
2026-12-02 12:20:19 UTC  DONE  all conditions hold
2026-12-02 12:52:14 UTC  DONE  all conditions hold
```

# How the run worked: P79_33_79_291

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_33_79_291

Page: cote 79, scan 291. Written by tools/done.py from out/progress.log, 2026-12-02 08:18:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:08:47 UTC  PLACES  places=11 pictures=2 his=0 placed_by_map=11
2026-12-02 08:10:12 UTC  CROP  P01 P01_c01.jpg scan_box=634,182,737,282 size=700x680
2026-12-02 08:10:12 UTC  CROP  P02 P02_c01.jpg scan_box=751,173,854,274 size=700x686
2026-12-02 08:10:12 UTC  CROP  P03 P03_c01.jpg scan_box=875,175,1109,264 size=700x266
2026-12-02 08:10:13 UTC  CROP  P04 P04_c01.jpg scan_box=1294,175,1447,270 size=700x435
2026-12-02 08:10:13 UTC  CROP  P05 P05_c01.jpg scan_box=1343,112,1649,265 size=700x350
2026-12-02 08:10:13 UTC  CROP  P06 P06_c01.jpg scan_box=588,271,676,359 size=700x700
2026-12-02 08:10:13 UTC  CROP  P07 P07_c01.jpg scan_box=468,474,657,584 size=700x407
2026-12-02 08:10:13 UTC  CROP  P08 P08_c01.jpg scan_box=638,564,797,645 size=700x357
2026-12-02 08:10:13 UTC  CROP  P09 P09_c01.jpg scan_box=1109,646,1358,740 size=700x264
2026-12-02 08:10:13 UTC  CROP  P10 P10_c01.jpg scan_box=476,701,794,808 size=700x236
2026-12-02 08:10:14 UTC  CROP  P11 P11_c01.jpg scan_box=426,840,880,953 size=700x174
2026-12-02 08:10:14 UTC  CROP  P11 P11_c02.jpg scan_box=885,826,1137,1006 size=700x500
2026-12-02 08:10:14 UTC  CROP  P11 P11_c03.jpg scan_box=1283,858,1666,1036 size=700x325
2026-12-02 08:11:32 UTC  CROP  P05 P05_c02.jpg scan_box=1449,108,1607,189 size=700x359
2026-12-02 08:11:54 UTC  READINGS  places=11 letters=20 seen_sha256=df88d5a1d9b2b2b9731de753971512ce275a64e7909d2ea760a491cce348fc43
2026-12-02 08:15:04 UTC  APPLY  places=11 changed=2 page_sha256=377b83398038814a8f32e591175ae79a0d1439d1de345bd42db9fbeb2e384501 answers_sha256=4fc920068f8f11754df9c46e750b749ce1b734b7c23467a35f0fd8b4607958dd unknown_commands=0
2026-12-02 08:15:04 UTC  DONE  all conditions hold
2026-12-02 08:18:00 UTC  DONE  all conditions hold
```

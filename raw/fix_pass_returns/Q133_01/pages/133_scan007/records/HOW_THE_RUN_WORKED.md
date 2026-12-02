# How the run worked: Q133_01_133_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q133_01_133_007

Page: cote 133, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 13:34:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:16:36 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=25
2026-12-02 13:18:19 UTC  CROP  P02 P02_c01.jpg scan_box=1034,203,1187,302 size=700x453
2026-12-02 13:18:19 UTC  CROP  P03 P03_c01.jpg scan_box=1485,159,1679,284 size=700x451
2026-12-02 13:18:19 UTC  CROP  P04 P04_c01.jpg scan_box=335,298,435,392 size=700x658
2026-12-02 13:18:19 UTC  CROP  P06 P06_c01.jpg scan_box=240,390,402,464 size=700x320
2026-12-02 13:18:19 UTC  CROP  P06 P06_c02.jpg scan_box=469,386,656,458 size=700x270
2026-12-02 13:18:19 UTC  CROP  P08 P08_c01.jpg scan_box=1401,526,1513,602 size=700x475
2026-12-02 13:18:20 UTC  CROP  P10 P10_c01.jpg scan_box=443,864,558,932 size=700x414
2026-12-02 13:18:20 UTC  CROP  P11 P11_c01.jpg scan_box=856,811,1153,894 size=700x196
2026-12-02 13:18:20 UTC  CROP  P17 P17_c01.jpg scan_box=1099,1302,1422,1398 size=700x208
2026-12-02 13:18:20 UTC  CROP  P18 P18_c01.jpg scan_box=1381,1401,1661,1474 size=700x182
2026-12-02 13:18:20 UTC  CROP  P20 P20_c01.jpg scan_box=573,1742,844,1844 size=700x263
2026-12-02 13:18:20 UTC  CROP  P21 P21_c01.jpg scan_box=681,1864,869,1937 size=700x272
2026-12-02 13:18:21 UTC  CROP  P23 P23_c01.jpg scan_box=1417,1948,1552,2019 size=700x368
2026-12-02 13:18:21 UTC  CROP  P25 P25_c01.jpg scan_box=432,2228,627,2305 size=700x276
2026-12-02 13:20:28 UTC  READINGS  places=13 letters=26 seen_sha256=87a78ce80c52f178c419da45c4834e7387b7eb23f0b51e8221797d85a14b22b8
2026-12-02 13:23:22 UTC  CROP  X01 X01_c01.jpg scan_box=1598,526,1669,609 size=599x700 on=G02
2026-12-02 13:24:56 UTC  APPLY  places=13 changed=8 page_sha256=b9a224b9cc393f51585cf6e0271bb75133151777ba5ded1463b496d745f4115d answers_sha256=3f322da885cddf4ffdf3a90b47082fc4e313017012414744046b6a6ce98a1f33 unknown_commands=0
2026-12-02 13:24:57 UTC  DONE  all conditions hold
2026-12-02 13:34:35 UTC  DONE  all conditions hold
```

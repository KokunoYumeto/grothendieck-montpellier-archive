# How the run worked: Q8_87_8_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q8_87_8_042

Page: cote 8, scan 42. Written by tools/done.py from out/progress.log, 2026-12-02 09:21:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:14:02 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=28
2026-12-02 09:15:18 UTC  CROP  P02 P02_c01.jpg scan_box=725,143,857,212 size=700x366
2026-12-02 09:15:18 UTC  CROP  P07 P07_c01.jpg scan_box=963,201,1083,261 size=700x350
2026-12-02 09:15:18 UTC  CROP  P08 P08_c01.jpg scan_box=388,307,548,377 size=700x306
2026-12-02 09:15:18 UTC  CROP  P09 P09_c01.jpg scan_box=442,347,915,497 size=700x222
2026-12-02 09:15:18 UTC  CROP  P09 P09_c02.jpg scan_box=1149,327,1302,455 size=700x586
2026-12-02 09:15:19 UTC  CROP  P10 P10_c01.jpg scan_box=304,555,466,658 size=700x445
2026-12-02 09:15:19 UTC  CROP  P11 P11_c01.jpg scan_box=444,668,702,749 size=700x220
2026-12-02 09:15:19 UTC  CROP  P13 P13_c01.jpg scan_box=1025,640,1227,715 size=700x260
2026-12-02 09:15:19 UTC  CROP  P14 P14_c01.jpg scan_box=242,736,481,847 size=700x325
2026-12-02 09:15:19 UTC  CROP  P15 P15_c01.jpg scan_box=943,717,1166,789 size=700x226
2026-12-02 09:15:19 UTC  CROP  P17 P17_c01.jpg scan_box=1336,722,1461,787 size=700x364
2026-12-02 09:15:20 UTC  CROP  P19 P19_c01.jpg scan_box=1275,793,1529,888 size=700x262
2026-12-02 09:15:20 UTC  CROP  P21 P21_c01.jpg scan_box=262,1012,797,1093 size=700x106
2026-12-02 09:15:20 UTC  CROP  P24 P24_c01.jpg scan_box=290,1339,506,1439 size=700x324
2026-12-02 09:15:20 UTC  CROP  P25 P25_c01.jpg scan_box=676,1306,870,1389 size=700x299
2026-12-02 09:15:20 UTC  CROP  P27 P27_c01.jpg scan_box=595,1551,1045,1652 size=700x157
2026-12-02 09:15:20 UTC  CROP  P28 P28_c01.jpg scan_box=272,1681,479,1843 size=700x548
2026-12-02 09:15:21 UTC  CROP  X01 X01_c01.jpg scan_box=501,1020,824,1171 size=700x327 on=G03
2026-12-02 09:15:21 UTC  CROP  X02 X02_c01.jpg scan_box=645,1423,1029,1542 size=700x217 on=G03
2026-12-02 09:16:49 UTC  READINGS  places=16 letters=32 seen_sha256=0d101f0b7698361bd298a0ab693c420c09b7f38c3ae2b551f81972b51f198d46
2026-12-02 09:19:18 UTC  APPLY  places=16 changed=4 page_sha256=0754cafd918283bafb82e39e4b5b1a55221bfc9550ce4d3239e582afbafabd90 answers_sha256=f0081e8445a4577b0f9c08954e74c477346a36b7277df42b1fedbde601861a1d unknown_commands=0
2026-12-02 09:19:19 UTC  DONE  all conditions hold
2026-12-02 09:21:27 UTC  DONE  all conditions hold
```

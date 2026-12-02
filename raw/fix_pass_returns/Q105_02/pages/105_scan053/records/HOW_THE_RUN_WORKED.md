# How the run worked: Q105_02_105_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q105_02_105_053

Page: cote 105, scan 53. Written by tools/done.py from out/progress.log, 2026-12-02 09:13:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:59:26 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=20
2026-12-02 09:00:50 UTC  CROP  P01 P01_c01.jpg scan_box=212,34,596,141 size=700x195
2026-12-02 09:00:50 UTC  CROP  P02 P02_c01.jpg scan_box=632,75,742,129 size=700x344
2026-12-02 09:00:50 UTC  CROP  P03 P03_c01.jpg scan_box=193,149,412,249 size=700x320
2026-12-02 09:00:50 UTC  CROP  P04 P04_c01.jpg scan_box=997,122,1235,246 size=700x365
2026-12-02 09:00:50 UTC  CROP  P06 P06_c01.jpg scan_box=646,326,933,415 size=700x217
2026-12-02 09:00:50 UTC  CROP  P06 P06_c02.jpg scan_box=664,451,937,557 size=700x272
2026-12-02 09:00:51 UTC  CROP  P07 P07_c01.jpg scan_box=502,612,948,691 size=700x124
2026-12-02 09:00:51 UTC  CROP  P10 P10_c01.jpg scan_box=715,790,966,859 size=700x192
2026-12-02 09:00:51 UTC  CROP  P11 P11_c01.jpg scan_box=1169,764,1404,827 size=700x188
2026-12-02 09:00:51 UTC  CROP  P12 P12_c01.jpg scan_box=852,861,1072,964 size=700x328
2026-12-02 09:00:51 UTC  CROP  P13 P13_c01.jpg scan_box=252,1025,612,1134 size=700x212
2026-12-02 09:00:52 UTC  CROP  P14 P14_c01.jpg scan_box=239,1222,474,1320 size=700x292
2026-12-02 09:00:52 UTC  CROP  P16 P16_c01.jpg scan_box=1203,1143,1422,1278 size=700x432
2026-12-02 09:00:52 UTC  CROP  P17 P17_c01.jpg scan_box=401,1311,670,1393 size=700x213
2026-12-02 09:00:52 UTC  CROP  P20 P20_c01.jpg scan_box=338,1549,735,1740 size=700x337
2026-12-02 09:02:19 UTC  CROP  P07 P07_c02.jpg scan_box=779,604,861,668 size=700x546
2026-12-02 09:02:19 UTC  CROP  P06 P06_c03.jpg scan_box=645,322,696,384 size=576x700
2026-12-02 09:02:19 UTC  CROP  P06 P06_c04.jpg scan_box=875,324,936,394 size=610x700
2026-12-02 09:02:19 UTC  CROP  P20 P20_c02.jpg scan_box=553,1656,669,1756 size=700x603
2026-12-02 09:03:49 UTC  READINGS  places=14 letters=27 seen_sha256=0ee003e40d60421d27680b0b4d3cb78620f8df041551167e91211cef9b1c9c0d
2026-12-02 09:11:06 UTC  APPLY  places=14 changed=8 page_sha256=e39d19afe7bfa88bd8a9c7278bda3670cf0b7a1bba105960292966b36ce611d8 answers_sha256=419f1abf025695eaad25fc1861b40c9ffc18616732ab834ac33fcc70fc5d48fe unknown_commands=0
2026-12-02 09:11:07 UTC  DONE  all conditions hold
2026-12-02 09:13:59 UTC  DONE  all conditions hold
```

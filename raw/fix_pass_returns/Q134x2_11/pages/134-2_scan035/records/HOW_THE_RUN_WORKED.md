# How the run worked: Q134x2_11_134-2_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_11_134-2_035

Page: cote 134-2, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 13:05:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:20:43 UTC  PLACES  places=10 pictures=8 his=0 placed_by_map=18
2026-12-02 12:21:45 UTC  CROP  P01 P01_c01.jpg scan_box=174,138,278,203 size=700x438
2026-12-02 12:21:45 UTC  CROP  P03 P03_c01.jpg scan_box=1456,517,1619,576 size=700x253
2026-12-02 12:21:46 UTC  CROP  P05 P05_c01.jpg scan_box=1086,1042,1220,1099 size=700x298
2026-12-02 12:21:46 UTC  CROP  P06 P06_c01.jpg scan_box=1553,1187,1670,1254 size=700x401
2026-12-02 12:21:46 UTC  CROP  P09 P09_c01.jpg scan_box=980,1412,1034,1475 size=600x700
2026-12-02 12:21:46 UTC  CROP  P10 P10_c01.jpg scan_box=714,1526,809,1579 size=700x391
2026-12-02 12:21:47 UTC  CROP  P11 P11_c01.jpg scan_box=473,1630,741,1682 size=700x136
2026-12-02 12:21:47 UTC  CROP  P12 P12_c01.jpg scan_box=1047,1736,1383,1790 size=700x113
2026-12-02 12:21:47 UTC  CROP  P13 P13_c01.jpg scan_box=768,1790,1083,1843 size=700x118
2026-12-02 12:21:47 UTC  CROP  P16 P16_c01.jpg scan_box=1381,1964,1635,2021 size=700x157
2026-12-02 12:23:04 UTC  READINGS  places=10 letters=10 seen_sha256=dff62c2ecf7c37e49ae5f21b0dc6a6f5520640429748f7dab16064ca2d866ff7
2026-12-02 12:24:17 UTC  CROP  X01 X01_c01.jpg scan_box=597,2135,865,2187 size=700x136 on=G08
2026-12-02 12:24:17 UTC  CROP  X02 X02_c01.jpg scan_box=1142,1200,1230,1262 size=700x493 on=G05
2026-12-02 12:25:39 UTC  APPLY  places=10 changed=8 page_sha256=818f629186adc094b563956dcf97708c39ad8081bf4c58427b154b928d54459b answers_sha256=88f172717c94f59816e159c7563127bee1c35ccc33a3edc8470868842449edaf unknown_commands=0
2026-12-02 12:25:39 UTC  DONE  all conditions hold
2026-12-02 13:05:22 UTC  DONE  all conditions hold
```

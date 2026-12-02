# How the run worked: Q10s_05_10_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_05_10_062

Page: cote 10, scan 62. Written by tools/done.py from out/progress.log, 2026-12-02 15:45:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 7 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:40:21 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=39
2026-12-02 15:41:10 UTC  CROP  P01 P01_c01.jpg scan_box=1497,409,1631,477 size=700x355
2026-12-02 15:41:10 UTC  CROP  P02 P02_c01.jpg scan_box=350,482,513,543 size=700x262
2026-12-02 15:41:10 UTC  CROP  P05 P05_c01.jpg scan_box=309,552,667,609 size=700x111
2026-12-02 15:41:11 UTC  CROP  P09 P09_c01.jpg scan_box=1436,595,1669,691 size=700x288
2026-12-02 15:41:11 UTC  CROP  P10 P10_c01.jpg scan_box=552,694,669,749 size=700x329
2026-12-02 15:41:11 UTC  CROP  P14 P14_c01.jpg scan_box=442,1052,590,1097 size=700x213
2026-12-02 15:41:11 UTC  CROP  P34 P34_c01.jpg scan_box=752,1955,1047,2031 size=700x180
2026-12-02 15:41:11 UTC  CROP  P36 P36_c01.jpg scan_box=1053,2041,1099,2092 size=631x700
2026-12-02 15:41:11 UTC  CROP  P37 P37_c01.jpg scan_box=1102,2044,1205,2095 size=700x347
2026-12-02 15:41:11 UTC  CROP  P38 P38_c01.jpg scan_box=1195,1995,1455,2092 size=700x261
2026-12-02 15:41:12 UTC  CROP  P39 P39_c01.jpg scan_box=1454,2027,1597,2101 size=700x362
2026-12-02 15:42:19 UTC  READINGS  places=11 letters=12 seen_sha256=ee8181940c68b79f0f788314f8741571a5eb316725c904931714bef297098122
2026-12-02 15:43:22 UTC  CROP  X01 X01_c01.jpg scan_box=628,1114,779,1175 size=700x283 on=G02
2026-12-02 15:43:42 UTC  CROP  X02 X02_c01.jpg scan_box=619,1229,819,1281 size=700x182 on=G02
2026-12-02 15:45:08 UTC  APPLY  places=11 changed=10 page_sha256=b3e9a2cc2367d2a093188be487b3b9398939f20a92a4ad270f8666f7e851cd68 answers_sha256=e20473cef6861a1092e677337c143606eef5201d5302ec9b30dd4bdeb90ddb7c unknown_commands=0
2026-12-02 15:45:08 UTC  DONE  all conditions hold
```

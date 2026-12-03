# How the run worked: Q157x5_16_157-5_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_16_157-5_081

Page: cote 157-5, scan 81. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:49:36 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=19
2026-12-03 15:50:24 UTC  CROP  P04 P04_c01.jpg scan_box=853,251,1184,336 size=700x180
2026-12-03 15:50:24 UTC  CROP  P05 P05_c01.jpg scan_box=226,416,336,480 size=700x407
2026-12-03 15:50:24 UTC  CROP  P05 P05_c02.jpg scan_box=374,357,880,469 size=700x155
2026-12-03 15:50:25 UTC  CROP  P06 P06_c01.jpg scan_box=938,451,1037,527 size=700x537
2026-12-03 15:50:25 UTC  CROP  P08 P08_c01.jpg scan_box=1299,622,1399,699 size=700x539 on=G01
2026-12-03 15:50:25 UTC  CROP  P11 P11_c01.jpg scan_box=1205,1156,1393,1255 size=700x369
2026-12-03 15:50:26 UTC  CROP  P14 P14_c01.jpg scan_box=952,1513,1039,1564 size=700x410
2026-12-03 15:50:27 UTC  CROP  P17 P17_c01.jpg scan_box=1378,1928,1510,2022 size=700x498
2026-12-03 15:51:25 UTC  READINGS  places=7 letters=7 seen_sha256=ac6796a66e0147e8aa6b94d54f23a02b8b4028c4b3e8966949cd332fe1948b60
2026-12-03 15:52:30 UTC  CROP  X01 X01_c01.jpg scan_box=513,1884,612,1943 size=700x417 on=G03
2026-12-03 15:53:16 UTC  APPLY  places=7 changed=8 page_sha256=82593872a4dec5ca806cc751cbb39316c41f5bce3667e7c5afdaceb2a7a49eac answers_sha256=9768b2bf18434bd5697fd045cc17e7768d4dc51adbe89f637e6fa0db97f8d87e unknown_commands=0
2026-12-03 15:53:16 UTC  DONE  all conditions hold
```

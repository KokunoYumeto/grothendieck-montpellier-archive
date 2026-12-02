# How the run worked: Q134x2_23_134-2_100

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_23_134-2_100

Page: cote 134-2, scan 100. Written by tools/done.py from out/progress.log, 2026-12-02 19:47:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:40:32 UTC  PLACES  places=5 pictures=7 his=0 placed_by_map=23
2026-12-02 19:41:43 UTC  CROP  P07 P07_c01.jpg scan_box=1273,962,1360,1013 size=700x410
2026-12-02 19:41:44 UTC  CROP  P11 P11_c01.jpg scan_box=1478,1169,1624,1222 size=700x254
2026-12-02 19:41:44 UTC  CROP  P19 P19_c01.jpg scan_box=1490,1855,1554,1895 size=700x438
2026-12-02 19:41:45 UTC  CROP  P20 P20_c01.jpg scan_box=884,1895,987,1947 size=700x353
2026-12-02 19:41:46 UTC  CROP  P21 P21_c01.jpg scan_box=471,2228,601,2291 size=700x339
2026-12-02 19:41:46 UTC  CROP  P21 P21_c02.jpg scan_box=1012,2231,1243,2294 size=700x191
2026-12-02 19:41:47 UTC  CROP  X01 X01_c01.jpg scan_box=596,638,699,703 size=700x442 on=G02
2026-12-02 19:41:47 UTC  CROP  P14 P14_c01.jpg scan_box=345,1342,412,1385 size=700x449 on=G04
2026-12-02 19:43:24 UTC  READINGS  places=5 letters=5 seen_sha256=09aeb57ac70fdc3f7db8aa22b4748b96c73d9582e28cc9eb99833952fe7548df
2026-12-02 19:46:57 UTC  APPLY  places=5 changed=3 page_sha256=ba7b406688b9c87f60d9b1d688f90fb39ab88f222614dd66df1e17b3f7cf91cd answers_sha256=b03f81691b665049deb7834fe20bfd7e107151c08554d999c82680f8c0d8591b unknown_commands=0
2026-12-02 19:46:57 UTC  DONE  all conditions hold
2026-12-02 19:47:30 UTC  DONE  all conditions hold
```

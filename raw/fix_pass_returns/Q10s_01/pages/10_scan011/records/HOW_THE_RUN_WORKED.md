# How the run worked: Q10s_01_10_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_01_10_011

Page: cote 10, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 15:51:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 6 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:44:46 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=36
2026-12-02 15:46:00 UTC  CROP  P04 P04_c01.jpg scan_box=1105,72,1422,168 size=700x212
2026-12-02 15:46:00 UTC  CROP  P05 P05_c01.jpg scan_box=1321,124,1454,187 size=700x332
2026-12-02 15:46:00 UTC  CROP  P09 P09_c01.jpg scan_box=1436,206,1594,278 size=700x319
2026-12-02 15:46:01 UTC  CROP  P10 P10_c01.jpg scan_box=718,277,785,328 size=700x533
2026-12-02 15:46:01 UTC  CROP  P11 P11_c01.jpg scan_box=505,362,684,432 size=700x274
2026-12-02 15:46:01 UTC  CROP  P13 P13_c01.jpg scan_box=912,440,1003,525 size=700x654
2026-12-02 15:46:01 UTC  CROP  P14 P14_c01.jpg scan_box=1096,601,1651,668 size=700x85
2026-12-02 15:46:01 UTC  CROP  P15 P15_c01.jpg scan_box=599,630,877,740 size=700x277
2026-12-02 15:46:02 UTC  CROP  P15 P15_c02.jpg scan_box=853,627,1118,737 size=700x291
2026-12-02 15:46:02 UTC  CROP  P15 P15_c03.jpg scan_box=429,738,820,857 size=700x213
2026-12-02 15:46:02 UTC  CROP  P15 P15_c04.jpg scan_box=962,728,1435,842 size=700x169
2026-12-02 15:46:02 UTC  CROP  P15 P15_c05.jpg scan_box=629,970,840,1032 size=700x206
2026-12-02 15:46:03 UTC  CROP  P16 P16_c01.jpg scan_box=346,1137,788,1245 size=700x171
2026-12-02 15:46:03 UTC  CROP  P28 P28_c01.jpg scan_box=1307,1819,1412,1881 size=700x413
2026-12-02 15:46:03 UTC  CROP  P29 P29_c01.jpg scan_box=615,1894,844,1979 size=700x260
2026-12-02 15:46:03 UTC  CROP  P32 P32_c01.jpg scan_box=386,2019,475,2083 size=700x503
2026-12-02 15:46:03 UTC  CROP  P35 P35_c01.jpg scan_box=818,2047,992,2121 size=700x298
2026-12-02 15:46:04 UTC  CROP  P35 P35_c02.jpg scan_box=1046,2029,1422,2126 size=700x181
2026-12-02 15:46:04 UTC  CROP  P36 P36_c01.jpg scan_box=1448,2026,1570,2105 size=700x453
2026-12-02 15:46:56 UTC  CROP  P01 P01_c01.jpg scan_box=926,15,1121,81 size=700x237
2026-12-02 15:47:34 UTC  READINGS  places=15 letters=15 seen_sha256=fd3ceba1d97dc432447195fe6e483f77b832a57b60810387542774abf6af6468
2026-12-02 15:48:58 UTC  CROP  X01 X01_c01.jpg scan_box=1306,1639,1388,1705 size=700x563 on=G05
2026-12-02 15:51:16 UTC  APPLY  places=15 changed=7 page_sha256=ac03808a8aa60a24cd4746a493b3add01e60727f3b8f305736e0daefcf6e45a1 answers_sha256=2ba7c6f553ca272c7883f481bd03278295311f0847f3aa934042e70e07d4f78c unknown_commands=0
2026-12-02 15:51:16 UTC  DONE  all conditions hold
```

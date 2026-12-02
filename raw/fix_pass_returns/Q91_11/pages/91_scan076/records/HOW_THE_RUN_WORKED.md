# How the run worked: Q91_11_91_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_11_91_076

Page: cote 91, scan 76. Written by tools/done.py from out/progress.log, 2026-12-02 13:00:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:41:38 UTC  PLACES  places=16 pictures=7 his=0 placed_by_map=25
2026-12-02 12:43:01 UTC  CROP  P02 P02_c01.jpg scan_box=620,537,907,622 size=700x207
2026-12-02 12:43:01 UTC  CROP  P03 P03_c01.jpg scan_box=700,631,1066,731 size=700x191
2026-12-02 12:43:01 UTC  CROP  P04 P04_c01.jpg scan_box=1114,666,1356,732 size=700x191
2026-12-02 12:43:02 UTC  CROP  P06 P06_c01.jpg scan_box=763,866,972,946 size=700x268
2026-12-02 12:43:02 UTC  CROP  P08 P08_c01.jpg scan_box=574,968,1099,1060 size=700x123
2026-12-02 12:43:02 UTC  CROP  P11 P11_c01.jpg scan_box=1197,1133,1314,1224 size=700x544
2026-12-02 12:43:02 UTC  CROP  P16 P16_c01.jpg scan_box=928,1540,1342,1667 size=700x215
2026-12-02 12:43:02 UTC  CROP  P18 P18_c01.jpg scan_box=1161,1938,1294,2018 size=700x421
2026-12-02 12:43:02 UTC  CROP  P19 P19_c01.jpg scan_box=1286,1884,1743,2035 size=700x231 on=page.jpg
2026-12-02 12:43:03 UTC  CROP  P21 P21_c01.jpg scan_box=519,2093,735,2163 size=700x227
2026-12-02 12:43:03 UTC  CROP  P22 P22_c01.jpg scan_box=699,2091,1171,2167 size=700x113
2026-12-02 12:43:03 UTC  CROP  P23 P23_c01.jpg scan_box=1185,2068,1550,2150 size=700x157
2026-12-02 12:43:03 UTC  CROP  P24 P24_c01.jpg scan_box=442,2154,876,2214 size=700x97
2026-12-02 12:43:03 UTC  CROP  P26 P26_c01.jpg scan_box=161,632,422,964 size=550x700 on=G02
2026-12-02 12:43:04 UTC  CROP  P27 P27_c01.jpg scan_box=169,954,413,1206 size=678x700 on=G03
2026-12-02 12:43:04 UTC  CROP  P28 P28_c01.jpg scan_box=27,1908,453,2190 size=700x463 on=page.jpg
2026-12-02 12:44:28 UTC  CROP  P16 P16_c02.jpg scan_box=518,1632,852,1786 size=700x323
2026-12-02 12:44:28 UTC  CROP  P19 P19_c02.jpg scan_box=1481,1844,1743,1980 size=700x363 on=page.jpg
2026-12-02 12:45:03 UTC  READINGS  places=16 letters=31 seen_sha256=4bebec85f7c825bd4c16b0041090006cc51814e6f5275aab84628746f4d17561
2026-12-02 12:46:30 UTC  CROP  X01 X01_c01.jpg scan_box=1559,2097,1684,2146 size=700x274 on=G06
2026-12-02 12:49:30 UTC  APPLY  places=16 changed=8 page_sha256=9777b746ccbbc260f5626ba131b35fb12293999b12c4f5adeea1d1c637b0a5d8 answers_sha256=bbdc3458bb2147f2f0adfff1809f1449ecc72e84821e54d9933eb74197dd65b5 unknown_commands=0
2026-12-02 12:49:30 UTC  DONE  all conditions hold
2026-12-02 12:57:56 UTC  DONE  all conditions hold
2026-12-02 12:59:40 UTC  APPLY  places=16 changed=8 page_sha256=9777b746ccbbc260f5626ba131b35fb12293999b12c4f5adeea1d1c637b0a5d8 answers_sha256=fa24521d9dea73abf6134710af83fbeaa69f541241ea6bb1a82297e9ae33efc7 unknown_commands=0
2026-12-02 12:59:40 UTC  DONE  all conditions hold
2026-12-02 13:00:31 UTC  DONE  all conditions hold
```

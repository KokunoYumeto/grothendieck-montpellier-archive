# How the run worked: Q142s_14_142_114

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_14_142_114

Page: cote 142, scan 114. Written by tools/done.py from out/progress.log, 2026-12-02 15:56:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:51:46 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=17
2026-12-02 15:53:14 UTC  CROP  P03 P03_c01.jpg scan_box=890,136,1028,217 size=700x411
2026-12-02 15:53:14 UTC  CROP  P04 P04_c01.jpg scan_box=717,197,999,311 size=700x283
2026-12-02 15:53:15 UTC  CROP  P10 P10_c01.jpg scan_box=1092,1252,1338,1312 size=700x171
2026-12-02 15:53:15 UTC  CROP  P11 P11_c01.jpg scan_box=1214,1368,1555,1469 size=700x207
2026-12-02 15:53:16 UTC  CROP  P15 P15_c01.jpg scan_box=274,1233,673,1597 size=700x639
2026-12-02 15:53:16 UTC  CROP  P29 P29_c01.jpg scan_box=608,1237,759,1343 size=700x491
2026-12-02 15:53:16 UTC  CROP  P37 P37_c01.jpg scan_box=574,1366,698,1461 size=700x536
2026-12-02 15:53:17 UTC  CROP  P46 P46_c01.jpg scan_box=426,2122,933,2204 size=700x113
2026-12-02 15:53:17 UTC  CROP  P47 P47_c01.jpg scan_box=766,2205,1036,2309 size=700x270
2026-12-02 15:53:18 UTC  CROP  X01 X01_c01.jpg scan_box=1086,1290,1651,1511 size=700x274 on=G03
2026-12-02 15:54:02 UTC  READINGS  places=9 letters=11 seen_sha256=bfd081be11c2f50e27596ee93f9818700ea73d8062d304b2b1f5aa22ad42287e
2026-12-02 15:55:04 UTC  CROP  P37 P37_c02.jpg scan_box=403,1284,585,1362 size=700x300
2026-12-02 15:55:05 UTC  CROP  X01 X01_c02.jpg scan_box=1090,1533,1417,1634 size=700x216 on=G03
2026-12-02 15:56:24 UTC  APPLY  places=9 changed=7 page_sha256=c1a8785c3049610ed766ae9c1f49ad9100b7722cba2b9dca69de5b8cdcc7e6e4 answers_sha256=f0e7b0fb6a5f88a8f4e5255ae27877b2548decafa82d80a21735ecdeeda35e94 unknown_commands=1
2026-12-02 15:56:24 UTC  DONE  all conditions hold
```

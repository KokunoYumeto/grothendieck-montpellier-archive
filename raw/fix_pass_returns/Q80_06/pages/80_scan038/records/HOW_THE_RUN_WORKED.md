# How the run worked: Q80_06_80_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_06_80_038

Page: cote 80, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 12:20:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:39:53 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=11
2026-12-02 11:41:15 UTC  CROP  P04 P04_c01.jpg scan_box=582,484,913,819 size=692x700
2026-12-02 11:41:15 UTC  CROP  P04 P04_c02.jpg scan_box=974,480,1275,845 size=577x700
2026-12-02 11:41:15 UTC  CROP  P05 P05_c01.jpg scan_box=1010,818,1605,938 size=700x141
2026-12-02 11:41:15 UTC  CROP  P06 P06_c01.jpg scan_box=867,965,1185,1090 size=700x275
2026-12-02 11:41:16 UTC  CROP  P07 P07_c01.jpg scan_box=1232,939,1645,1042 size=700x175
2026-12-02 11:41:16 UTC  CROP  P08 P08_c01.jpg scan_box=1046,1194,1587,1293 size=700x128
2026-12-02 11:41:16 UTC  CROP  P08 P08_c02.jpg scan_box=1043,1377,1426,1519 size=700x260
2026-12-02 11:41:16 UTC  CROP  P08 P08_c03.jpg scan_box=703,1378,1035,1604 size=700x477
2026-12-02 11:41:16 UTC  CROP  P08 P08_c04.jpg scan_box=1044,1490,1650,1626 size=700x157
2026-12-02 11:41:17 UTC  CROP  P09 P09_c01.jpg scan_box=532,1766,1095,1837 size=700x88
2026-12-02 11:41:17 UTC  CROP  P10 P10_c01.jpg scan_box=888,1765,1248,1831 size=700x128
2026-12-02 11:41:17 UTC  CROP  P11 P11_c01.jpg scan_box=461,1848,797,2049 size=700x419
2026-12-02 11:41:17 UTC  CROP  P11 P11_c02.jpg scan_box=918,1875,1124,2116 size=598x700
2026-12-02 11:41:17 UTC  CROP  P11 P11_c03.jpg scan_box=911,2103,1351,2294 size=700x304
2026-12-02 11:41:18 UTC  CROP  P12 P12_c01.jpg scan_box=11,11,84,96 size=601x700 on=page.jpg
2026-12-02 11:42:29 UTC  READINGS  places=10 letters=20 seen_sha256=dd44c09708f184b75a85038b19d75d02b1f414b4bad3f2336eed797156e3a0c9
2026-12-02 11:43:43 UTC  CROP  P12 P12_c02.jpg scan_box=699,1380,1023,1604 size=700x484 on=G04
2026-12-02 11:43:43 UTC  CROP  X01 X01_c01.jpg scan_box=280,184,824,257 size=700x94 on=G01
2026-12-02 11:44:45 UTC  APPLY  places=10 changed=2 page_sha256=ae06aad76ae2dde9be1011dc528157d7f4e1c7d68825b17be3870a8dcafd2732 answers_sha256=2df7b406234aa9ae0de5fb8591c9b0f4f6ef90462b8dfe4f3660a487ea33f799 unknown_commands=0
2026-12-02 11:44:45 UTC  DONE  all conditions hold
2026-12-02 12:20:07 UTC  DONE  all conditions hold
```

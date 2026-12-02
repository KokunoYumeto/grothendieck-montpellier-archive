# How the run worked: Q67_04_67_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_04_67_028

Page: cote 67, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 19:52:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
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
| INK | 1 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:41:24 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=13
2026-12-02 19:42:50 UTC  CROP  P01 P01_c01.jpg scan_box=937,401,1086,500 size=700x465
2026-12-02 19:42:50 UTC  CROP  P04 P04_c01.jpg scan_box=389,681,944,845 size=700x207
2026-12-02 19:42:51 UTC  CROP  P05 P05_c01.jpg scan_box=1103,672,1411,808 size=700x309
2026-12-02 19:42:51 UTC  CROP  P06 P06_c01.jpg scan_box=1081,803,1258,877 size=700x293
2026-12-02 19:42:52 UTC  CROP  P07 P07_c01.jpg scan_box=1145,1073,1357,1156 size=700x274
2026-12-02 19:42:52 UTC  CROP  P08 P08_c01.jpg scan_box=543,1187,686,1263 size=700x372
2026-12-02 19:42:53 UTC  CROP  P09 P09_c01.jpg scan_box=872,1165,978,1264 size=700x654
2026-12-02 19:42:54 UTC  CROP  P10 P10_c01.jpg scan_box=1160,1166,1301,1246 size=700x397
2026-12-02 19:42:54 UTC  CROP  P11 P11_c01.jpg scan_box=517,1375,690,1557 size=665x700
2026-12-02 19:42:55 UTC  CROP  P13 P13_c01.jpg scan_box=376,2186,698,2277 size=700x198
2026-12-02 19:42:55 UTC  CROP  P13 P13_c02.jpg scan_box=677,2183,1101,2277 size=700x155
2026-12-02 19:42:56 UTC  CROP  P03 P03_c01.jpg scan_box=175,513,508,625 size=700x235 on=G01
2026-12-02 19:46:06 UTC  READINGS  places=10 letters=20 seen_sha256=b4446fbba3b06e2f7041de6e698ace83bc8242bea85d0ce2feae3a11f0975154
2026-12-02 19:47:59 UTC  CROP  X01 X01_c01.jpg scan_box=275,519,469,618 size=700x357 on=G01
2026-12-02 19:51:50 UTC  APPLY  places=10 changed=5 page_sha256=470f58e7d824fa2608c1e7dc9b42d07148d948ffd09c08fca5e16c4b1385c70d answers_sha256=f039d35965446df66a6ea2dbf53ca92bd1621a346db9c2bbcc859b51d296b0c1 unknown_commands=0
2026-12-02 19:51:50 UTC  DONE  all conditions hold
2026-12-02 19:52:27 UTC  DONE  all conditions hold
```

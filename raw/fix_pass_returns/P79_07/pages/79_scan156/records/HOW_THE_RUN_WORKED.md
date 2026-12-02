# How the run worked: P79_07_79_156

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_07_79_156

Page: cote 79, scan 156. Written by tools/done.py from out/progress.log, 2026-12-02 08:32:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PLAIN | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:04:51 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=19
2026-12-02 08:06:36 UTC  CROP  P01 P01_c01.jpg scan_box=620,136,811,231 size=700x348
2026-12-02 08:06:36 UTC  CROP  P01 P01_c02.jpg scan_box=1157,211,1445,340 size=700x314
2026-12-02 08:06:36 UTC  CROP  P03 P03_c01.jpg scan_box=639,447,752,537 size=700x558
2026-12-02 08:06:36 UTC  CROP  P03 P03_c02.jpg scan_box=792,422,1015,660 size=656x700
2026-12-02 08:06:36 UTC  CROP  P05 P05_c01.jpg scan_box=939,749,1337,869 size=700x211
2026-12-02 08:06:37 UTC  CROP  P06 P06_c01.jpg scan_box=841,1077,1055,1289 size=700x693
2026-12-02 08:06:37 UTC  CROP  P06 P06_c02.jpg scan_box=1054,1082,1441,1251 size=700x306
2026-12-02 08:06:37 UTC  CROP  P11 P11_c01.jpg scan_box=318,1579,1146,1769 size=700x161
2026-12-02 08:06:37 UTC  CROP  P12 P12_c01.jpg scan_box=850,1731,1196,1832 size=700x204
2026-12-02 08:06:37 UTC  CROP  P17 P17_c01.jpg scan_box=984,1961,1115,2020 size=700x315 on=G05
2026-12-02 08:06:37 UTC  CROP  P19 P19_c01.jpg scan_box=784,2138,1217,2255 size=700x189
2026-12-02 08:06:38 UTC  CROP  P20 P20_c01.jpg scan_box=1401,2092,1576,2288 size=625x700
2026-12-02 08:06:38 UTC  CROP  P09 P09_c01.jpg scan_box=1255,1324,1632,1404 size=700x149 on=G03
2026-12-02 08:06:38 UTC  CROP  P16 P16_c01.jpg scan_box=862,1963,973,2015 size=700x328 on=G05
2026-12-02 08:08:22 UTC  READINGS  places=11 letters=22 seen_sha256=d0913082db15ab3939a2e7e1e5cc50157d7def211e28d2fea862b4c5fe650f09
2026-12-02 08:09:25 UTC  CROP  P05 P05_c02.jpg scan_box=1458,796,1611,884 size=700x403
2026-12-02 08:10:53 UTC  APPLY  places=11 changed=4 page_sha256=5ba00f62bd88c4dbef788782093a3b59da71ec54394efd577c92d676c978099f answers_sha256=3a07edc965fb7c47aeed3f0b9145caa46fcd2e11e80f3a688266c908b7a0ebcc unknown_commands=0
2026-12-02 08:10:54 UTC  DONE  all conditions hold
2026-12-02 08:28:32 UTC  APPLY  places=11 changed=4 page_sha256=5ba00f62bd88c4dbef788782093a3b59da71ec54394efd577c92d676c978099f answers_sha256=f54c2f18d885a8344de620f4b936c76d30029f88a656b563dd43f4e65bd1fb08 unknown_commands=0
2026-12-02 08:28:32 UTC  DONE  all conditions hold
2026-12-02 08:32:37 UTC  DONE  all conditions hold
```

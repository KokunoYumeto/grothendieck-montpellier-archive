# How the run worked: Q84_20_84_126

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_20_84_126

Page: cote 84, scan 126. Written by tools/done.py from out/progress.log, 2026-12-02 11:57:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:35:47 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=12
2026-12-02 11:36:50 UTC  CROP  P01 P01_c01.jpg scan_box=313,65,1001,230 size=700x168
2026-12-02 11:36:50 UTC  CROP  P01 P01_c02.jpg scan_box=1000,54,1529,252 size=700x262
2026-12-02 11:36:50 UTC  CROP  P02 P02_c01.jpg scan_box=954,615,1336,712 size=700x178
2026-12-02 11:36:51 UTC  CROP  P02 P02_c02.jpg scan_box=313,722,1437,855 size=700x83
2026-12-02 11:36:51 UTC  CROP  P04 P04_c01.jpg scan_box=1153,915,1493,1011 size=700x198
2026-12-02 11:36:51 UTC  CROP  P06 P06_c01.jpg scan_box=607,1143,1350,1235 size=700x87
2026-12-02 11:36:51 UTC  CROP  P07 P07_c01.jpg scan_box=456,1201,1571,1309 size=700x68
2026-12-02 11:36:51 UTC  CROP  P09 P09_c01.jpg scan_box=346,1447,1522,1549 size=700x61
2026-12-02 11:36:52 UTC  CROP  P10 P10_c01.jpg scan_box=867,1481,1181,1575 size=700x210
2026-12-02 11:36:52 UTC  CROP  P11 P11_c01.jpg scan_box=205,1634,573,1968 size=700x635
2026-12-02 11:36:52 UTC  CROP  P11 P11_c02.jpg scan_box=442,1597,845,1956 size=700x624
2026-12-02 11:36:52 UTC  CROP  P12 P12_c01.jpg scan_box=1122,1562,1501,1794 size=700x428
2026-12-02 11:36:52 UTC  CROP  X01 X01_c01.jpg scan_box=598,1048,870,1142 size=700x242 on=G02
2026-12-02 11:38:02 UTC  CROP  P01 P01_c03.jpg scan_box=694,422,884,530 size=700x398
2026-12-02 11:38:03 UTC  CROP  P03 P03_c01.jpg scan_box=815,840,1122,1014 size=700x397 on=G01
2026-12-02 11:38:03 UTC  CROP  P11 P11_c03.jpg scan_box=205,1879,467,1989 size=700x294
2026-12-02 11:38:36 UTC  READINGS  places=11 letters=19 seen_sha256=a57440d2e1baa1c43c6442e2309c7d8a2014fc1cdef38f0a798c82d93762270c
2026-12-02 11:41:34 UTC  APPLY  places=11 changed=10 page_sha256=fa3c1c1ce3cddefa7f77342fac6384c4e5fcb4737785a0d56669b5c8703d0fb0 answers_sha256=de27df689b94af62dff250915d308507fd357c743c5e77436f973f3584a790d1 unknown_commands=0
2026-12-02 11:41:34 UTC  DONE  all conditions hold
2026-12-02 11:56:19 UTC  APPLY  places=11 changed=10 page_sha256=6a2c09692f2af8e58f23b065fb1c52c2a01790cd147102b03d85347246684e86 answers_sha256=883f9a6cfd07f702be1b28e4d8e85ce1ee20665c4a90a4312bb76946e7038422 unknown_commands=0
2026-12-02 11:56:19 UTC  DONE  all conditions hold
2026-12-02 11:57:12 UTC  DONE  all conditions hold
```

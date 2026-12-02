# How the run worked: Q132_04_132_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q132_04_132_024

Page: cote 132, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 09:19:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:11:34 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=28
2026-12-02 09:12:45 UTC  CROP  P03 P03_c01.jpg scan_box=282,152,505,213 size=700x191
2026-12-02 09:12:45 UTC  CROP  P04 P04_c01.jpg scan_box=535,142,785,212 size=700x196
2026-12-02 09:12:45 UTC  CROP  P05 P05_c01.jpg scan_box=1175,151,1365,233 size=700x302
2026-12-02 09:12:45 UTC  CROP  P06 P06_c01.jpg scan_box=284,228,414,300 size=700x388
2026-12-02 09:12:45 UTC  CROP  P06 P06_c02.jpg scan_box=434,231,797,309 size=700x150
2026-12-02 09:12:46 UTC  CROP  P10 P10_c01.jpg scan_box=247,634,534,707 size=700x178
2026-12-02 09:12:46 UTC  CROP  P16 P16_c01.jpg scan_box=895,961,989,1036 size=700x559
2026-12-02 09:12:46 UTC  CROP  P17 P17_c01.jpg scan_box=1314,955,1555,1041 size=700x250
2026-12-02 09:12:46 UTC  CROP  P18 P18_c01.jpg scan_box=829,1046,940,1109 size=700x397
2026-12-02 09:12:46 UTC  CROP  P19 P19_c01.jpg scan_box=936,1051,1086,1115 size=700x299
2026-12-02 09:12:46 UTC  CROP  P20 P20_c01.jpg scan_box=253,1134,331,1186 size=700x467
2026-12-02 09:12:46 UTC  CROP  P21 P21_c01.jpg scan_box=981,1109,1299,1181 size=700x158
2026-12-02 09:12:47 UTC  CROP  P22 P22_c01.jpg scan_box=1307,1109,1559,1178 size=700x192
2026-12-02 09:12:47 UTC  CROP  P23 P23_c01.jpg scan_box=250,1196,529,1268 size=700x181
2026-12-02 09:12:47 UTC  CROP  P24 P24_c01.jpg scan_box=527,1204,730,1268 size=700x221
2026-12-02 09:12:47 UTC  CROP  P26 P26_c01.jpg scan_box=426,1265,522,1361 size=700x700
2026-12-02 09:12:47 UTC  CROP  P27 P27_c01.jpg scan_box=1211,1360,1321,1448 size=700x560
2026-12-02 09:12:47 UTC  CROP  P28 P28_c01.jpg scan_box=247,1544,360,1644 size=700x619
2026-12-02 09:12:48 UTC  CROP  X01 X01_c01.jpg scan_box=953,1369,1039,1434 size=700x529 on=G03
2026-12-02 09:14:00 UTC  READINGS  places=18 letters=35 seen_sha256=67ad286659cbdde6f5d34e052e2bcdabf3ce8529c3279bebf3d82f9366b04c63
2026-12-02 09:17:12 UTC  APPLY  places=18 changed=10 page_sha256=976e9ed4aaeee1efc214f0d99077ce745ed22fc86cde876745dc23423f308bd0 answers_sha256=71ee2ece483c3fa9fd22b5e6502fae49f9926b55b0c6fbfc4e6050fd22e668d5 unknown_commands=0
2026-12-02 09:17:12 UTC  DONE  all conditions hold
2026-12-02 09:19:53 UTC  DONE  all conditions hold
```

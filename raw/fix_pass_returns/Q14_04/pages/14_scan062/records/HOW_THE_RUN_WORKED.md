# How the run worked: Q14_04_14_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_04_14_062

Page: cote 14, scan 62. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:44:28 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=18
2026-12-02 11:45:34 UTC  CROP  P02 P02_c01.jpg scan_box=493,73,601,141 size=700x441
2026-12-02 11:45:35 UTC  CROP  P05 P05_c01.jpg scan_box=1504,205,1629,268 size=700x353
2026-12-02 11:45:35 UTC  CROP  P08 P08_c01.jpg scan_box=1198,759,1579,887 size=700x235
2026-12-02 11:45:35 UTC  CROP  P09 P09_c01.jpg scan_box=217,951,538,1075 size=700x270
2026-12-02 11:45:35 UTC  CROP  P10 P10_c01.jpg scan_box=1127,954,1376,1038 size=700x236
2026-12-02 11:45:35 UTC  CROP  P11 P11_c01.jpg scan_box=437,1304,683,1410 size=700x302
2026-12-02 11:45:36 UTC  CROP  P11 P11_c02.jpg scan_box=712,1303,855,1412 size=700x534
2026-12-02 11:45:36 UTC  CROP  P12 P12_c01.jpg scan_box=1021,1573,1527,1721 size=700x205
2026-12-02 11:45:36 UTC  CROP  P14 P14_c01.jpg scan_box=209,1889,612,1996 size=700x186
2026-12-02 11:45:36 UTC  CROP  P15 P15_c01.jpg scan_box=833,1864,1396,1973 size=700x136
2026-12-02 11:45:36 UTC  CROP  P16 P16_c01.jpg scan_box=227,1989,654,2078 size=700x146
2026-12-02 11:45:37 UTC  CROP  P16 P16_c02.jpg scan_box=708,1980,1048,2075 size=700x196
2026-12-02 11:45:37 UTC  CROP  P17 P17_c01.jpg scan_box=1011,2025,1584,2104 size=700x97
2026-12-02 11:45:37 UTC  CROP  P21 P21_c01.jpg scan_box=21,900,194,1135 size=515x700 on=G02
2026-12-02 11:47:20 UTC  READINGS  places=12 letters=23 seen_sha256=c5f971afbdcd7ca31b22e6f6794eac892e58deff6a24c720f1a48f38ea7cbc66
2026-12-02 11:48:31 UTC  CROP  P09 P09_c02.jpg scan_box=225,995,304,1061 size=700x585
2026-12-02 11:48:31 UTC  CROP  P16 P16_c03.jpg scan_box=220,2004,292,2075 size=700x690
2026-12-02 11:50:52 UTC  APPLY  places=12 changed=2 page_sha256=6e7685f6ccdbba62ead32af93268993f02080a76e118cd3b30da726435c8e556 answers_sha256=f99fb7a3a20ba4624bf78d73516455d69cb26a5ac39534d67c045331c29bf23d unknown_commands=0
2026-12-02 11:50:52 UTC  DONE  all conditions hold
2026-12-02 12:19:08 UTC  DONE  all conditions hold
```

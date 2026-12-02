# How the run worked: Q88_03_88_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q88_03_88_014

Page: cote 88, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 09:06:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:21:32 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=22
2026-12-02 08:22:59 UTC  CROP  P01 P01_c01.jpg scan_box=1375,130,1667,217 size=700x209
2026-12-02 08:22:59 UTC  CROP  P03 P03_c01.jpg scan_box=569,354,905,466 size=700x233
2026-12-02 08:22:59 UTC  CROP  P04 P04_c01.jpg scan_box=1075,350,1331,436 size=700x235
2026-12-02 08:23:00 UTC  CROP  P05 P05_c01.jpg scan_box=257,467,561,540 size=700x168
2026-12-02 08:23:00 UTC  CROP  P06 P06_c01.jpg scan_box=1143,428,1457,515 size=700x194
2026-12-02 08:23:00 UTC  CROP  P07 P07_c01.jpg scan_box=267,514,755,606 size=700x132 on=G02
2026-12-02 08:23:00 UTC  CROP  P07 P07_c02.jpg scan_box=747,510,1274,620 size=700x146 on=G02
2026-12-02 08:23:00 UTC  CROP  P07 P07_c03.jpg scan_box=1242,483,1671,603 size=700x196 on=G02
2026-12-02 08:23:00 UTC  CROP  P11 P11_c01.jpg scan_box=883,663,1040,728 size=700x290
2026-12-02 08:23:01 UTC  CROP  P12 P12_c01.jpg scan_box=292,956,931,1048 size=700x101
2026-12-02 08:23:01 UTC  CROP  P13 P13_c01.jpg scan_box=592,1208,1316,1327 size=700x115
2026-12-02 08:23:01 UTC  CROP  P14 P14_c01.jpg scan_box=748,1350,1062,1438 size=700x196
2026-12-02 08:23:01 UTC  CROP  P15 P15_c01.jpg scan_box=373,1439,734,1550 size=700x215
2026-12-02 08:23:01 UTC  CROP  P16 P16_c01.jpg scan_box=1398,1519,1667,1609 size=700x234
2026-12-02 08:23:01 UTC  CROP  P17 P17_c01.jpg scan_box=1223,1876,1524,1962 size=700x200
2026-12-02 08:23:02 UTC  CROP  P18 P18_c01.jpg scan_box=271,2125,434,2221 size=700x412
2026-12-02 08:23:02 UTC  CROP  P20 P20_c01.jpg scan_box=552,2217,692,2302 size=700x425
2026-12-02 08:23:02 UTC  CROP  P22 P22_c01.jpg scan_box=1223,2188,1498,2292 size=700x265
2026-12-02 08:24:46 UTC  CROP  P02 P02_c01.jpg scan_box=294,257,414,336 size=700x461
2026-12-02 08:24:46 UTC  CROP  P07 P07_c04.jpg scan_box=1461,459,1669,616 size=700x528
2026-12-02 08:25:34 UTC  READINGS  places=18 letters=36 seen_sha256=9629ffe7e642dc60dc0bd5ae390bd4ac5659b6a3397ffc414b2aad45e4b74c7b
2026-12-02 08:31:23 UTC  APPLY  places=18 changed=8 page_sha256=ff24c9b27210109f36df03ccda4d06ca4dbc87edc90ee8dff29dd96269998ce2 answers_sha256=8034a6aa9c15456fad83108416b95263ecbd2ed273335a57c1aff62895163bf8 unknown_commands=0
2026-12-02 08:31:23 UTC  DONE  all conditions hold
2026-12-02 09:00:27 UTC  DONE  all conditions hold
2026-12-02 09:06:12 UTC  DONE  all conditions hold
```

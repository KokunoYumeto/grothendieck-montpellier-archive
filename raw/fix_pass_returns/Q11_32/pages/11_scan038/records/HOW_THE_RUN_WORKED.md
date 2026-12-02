# How the run worked: Q11_32_11_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q11_32_11_038

Page: cote 11, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:40:15 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=21
2026-12-02 08:41:03 UTC  CROP  P02 P02_c01.jpg scan_box=950,194,1238,292 size=700x238
2026-12-02 08:41:04 UTC  CROP  P06 P06_c01.jpg scan_box=295,534,698,615 size=700x141
2026-12-02 08:41:04 UTC  CROP  P08 P08_c01.jpg scan_box=1100,663,1277,728 size=700x257
2026-12-02 08:41:04 UTC  CROP  P10 P10_c01.jpg scan_box=622,1132,740,1198 size=700x392
2026-12-02 08:41:04 UTC  CROP  P12 P12_c01.jpg scan_box=605,1233,785,1306 size=700x284
2026-12-02 08:41:04 UTC  CROP  P13 P13_c01.jpg scan_box=471,1302,745,1386 size=700x215
2026-12-02 08:41:05 UTC  CROP  P17 P17_c01.jpg scan_box=692,1512,1035,1591 size=700x161
2026-12-02 08:41:05 UTC  CROP  P17 P17_c02.jpg scan_box=1048,1498,1431,1590 size=700x168
2026-12-02 08:41:05 UTC  CROP  P18 P18_c01.jpg scan_box=431,1634,937,1721 size=700x120
2026-12-02 08:41:05 UTC  CROP  P20 P20_c01.jpg scan_box=1405,1706,1528,1779 size=700x415
2026-12-02 08:41:05 UTC  CROP  P21 P21_c01.jpg scan_box=484,1823,845,1890 size=700x130
2026-12-02 08:42:00 UTC  READINGS  places=15 letters=30 seen_sha256=d3961f2e6abc0fb2d042fd6a488b5b9946e419f4bc088802377a9b652fb1e954
2026-12-02 08:43:05 UTC  CROP  P10 P10_c02.jpg scan_box=505,1131,788,1212 size=700x200
2026-12-02 08:43:05 UTC  CROP  P12 P12_c02.jpg scan_box=497,1217,804,1311 size=700x214
2026-12-02 08:43:06 UTC  CROP  X01 X01_c01.jpg scan_box=391,133,574,209 size=700x291 on=G01
2026-12-02 08:43:06 UTC  CROP  X02 X02_c01.jpg scan_box=600,288,777,353 size=700x257 on=G01
2026-12-02 08:44:02 UTC  APPLY  places=15 changed=8 page_sha256=61173d5079e74e756a344ce6313af9ba7f0e80dcc499712aa60791fd2e570b69 answers_sha256=ac7645116afa5515b9c42289c4b0c3d5b942262a29f18bc7e1c73745d4451c8b unknown_commands=0
2026-12-02 08:44:02 UTC  DONE  all conditions hold
2026-12-02 09:03:30 UTC  DONE  all conditions hold
```

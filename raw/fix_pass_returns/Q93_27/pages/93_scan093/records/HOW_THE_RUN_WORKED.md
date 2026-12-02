# How the run worked: Q93_27_93_093

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_27_93_093

Page: cote 93, scan 93. Written by tools/done.py from out/progress.log, 2026-12-02 09:06:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SKELETON | 6 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 20 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| changed, without a close-up | 1 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: P20 (none (G05 x1.00)).

## The log

```
2026-12-02 08:22:09 UTC  PLACES  places=24 pictures=6 his=0 placed_by_map=26
2026-12-02 08:24:04 UTC  CROP  P03 P03_c01.jpg scan_box=471,190,641,255 size=700x268
2026-12-02 08:24:04 UTC  CROP  P04 P04_c01.jpg scan_box=706,191,1179,241 size=700x74
2026-12-02 08:24:04 UTC  CROP  P05 P05_c01.jpg scan_box=1204,175,1397,242 size=700x243
2026-12-02 08:24:05 UTC  CROP  P06 P06_c01.jpg scan_box=326,268,454,336 size=700x372
2026-12-02 08:24:05 UTC  CROP  P07 P07_c01.jpg scan_box=1056,269,1314,330 size=700x166 on=G01
2026-12-02 08:24:05 UTC  CROP  P08 P08_c01.jpg scan_box=534,409,658,499 size=700x508
2026-12-02 08:24:05 UTC  CROP  P08 P08_c02.jpg scan_box=656,437,867,527 size=700x299
2026-12-02 08:24:05 UTC  CROP  P09 P09_c01.jpg scan_box=882,423,1012,509 size=700x463
2026-12-02 08:24:05 UTC  CROP  P10 P10_c01.jpg scan_box=291,836,1473,925 size=700x53 on=page.jpg
2026-12-02 08:24:05 UTC  CROP  P11 P11_c01.jpg scan_box=553,1005,1310,1094 size=700x82 on=page.jpg
2026-12-02 08:24:06 UTC  CROP  P11 P11_c02.jpg scan_box=656,1085,798,1163 size=700x385
2026-12-02 08:24:06 UTC  CROP  P13 P13_c01.jpg scan_box=977,1263,1265,1316 size=700x129
2026-12-02 08:24:33 UTC  CROP  P15 P15_c01.jpg scan_box=351,1391,513,1445 size=700x233
2026-12-02 08:24:33 UTC  CROP  P16 P16_c01.jpg scan_box=567,1390,631,1441 size=700x558
2026-12-02 08:24:33 UTC  CROP  P17 P17_c01.jpg scan_box=659,1385,746,1441 size=700x451
2026-12-02 08:24:33 UTC  CROP  P18 P18_c01.jpg scan_box=1051,1360,1471,1453 size=700x155
2026-12-02 08:24:34 UTC  CROP  P19 P19_c01.jpg scan_box=1276,1495,1335,1545 size=700x593
2026-12-02 08:24:34 UTC  CROP  P21 P21_c01.jpg scan_box=543,1622,804,1755 size=700x357
2026-12-02 08:24:34 UTC  CROP  P21 P21_c02.jpg scan_box=879,1608,1273,1693 size=700x151
2026-12-02 08:24:34 UTC  CROP  P23 P23_c01.jpg scan_box=654,1989,768,2051 size=700x381
2026-12-02 08:24:34 UTC  CROP  P24 P24_c01.jpg scan_box=367,2074,503,2140 size=700x340
2026-12-02 08:24:34 UTC  CROP  P26 P26_c01.jpg scan_box=386,2131,636,2201 size=700x196
2026-12-02 08:24:34 UTC  CROP  P27 P27_c01.jpg scan_box=1247,2120,1415,2191 size=700x296
2026-12-02 08:24:35 UTC  CROP  P28 P28_c01.jpg scan_box=84,2162,162,2236 size=700x664
2026-12-02 08:25:16 UTC  CROP  P10 P10_c02.jpg scan_box=1063,839,1299,925 size=700x255 on=page.jpg
2026-12-02 08:25:16 UTC  CROP  P16 P16_c02.jpg scan_box=612,1404,654,1444 size=700x667
2026-12-02 08:25:16 UTC  CROP  P11 P11_c03.jpg scan_box=1116,1078,1251,1150 size=700x373
2026-12-02 08:25:16 UTC  CROP  P19 P19_c02.jpg scan_box=356,1440,941,1519 size=700x95 on=G04
2026-12-02 08:26:14 UTC  READINGS  places=24 letters=47 seen_sha256=a63a26207530aefc796312793dff6a5f9b315ceac8367723705ae0f8e35ada2e
2026-12-02 08:27:32 UTC  CROP  P09 P09_c02.jpg scan_box=753,657,872,734 size=700x453 on=G02
2026-12-02 08:27:32 UTC  CROP  P28 P28_c02.jpg scan_box=567,1537,769,1612 size=700x260 on=G04
2026-12-02 08:30:40 UTC  APPLY  places=24 changed=14 page_sha256=168d24156a7f2d75363e09a162cc7ab1b76afd0bf12cb9c39ee35ff8185d810d answers_sha256=b836b47d7873f3559c2f1e39ffd0ac89287e85ed0b9e1b1abdf05784a2b9f170 unknown_commands=0
2026-12-02 08:30:41 UTC  DONE  all conditions hold
2026-12-02 09:03:56 UTC  APPLY  places=24 changed=14 page_sha256=168d24156a7f2d75363e09a162cc7ab1b76afd0bf12cb9c39ee35ff8185d810d answers_sha256=f3872fa8a5e6c758f7b0a38ae2aa935d4b785d52b5bc5b5b949941b52821745b unknown_commands=0
2026-12-02 09:03:57 UTC  DONE  all conditions hold
2026-12-02 09:06:47 UTC  DONE  all conditions hold
```

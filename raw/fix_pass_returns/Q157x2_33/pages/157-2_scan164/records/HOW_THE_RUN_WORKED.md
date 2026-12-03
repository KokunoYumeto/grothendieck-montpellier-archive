# How the run worked: Q157x2_33_157-2_164

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_33_157-2_164

Page: cote 157-2, scan 164. Written by tools/done.py from out/progress.log, 2026-12-03 18:43:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:41:07 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=19
2026-12-03 18:41:46 UTC  CROP  P01 P01_c01.jpg scan_box=850,86,921,140 size=700x532
2026-12-03 18:41:46 UTC  CROP  P06 P06_c01.jpg scan_box=385,600,521,677 size=700x396
2026-12-03 18:41:47 UTC  CROP  P07 P07_c01.jpg scan_box=1053,517,1169,610 size=700x561
2026-12-03 18:41:47 UTC  CROP  P10 P10_c01.jpg scan_box=304,763,391,870 size=569x700
2026-12-03 18:41:47 UTC  CROP  P11 P11_c01.jpg scan_box=368,799,438,859 size=700x600
2026-12-03 18:41:47 UTC  CROP  P14 P14_c01.jpg scan_box=629,1026,773,1088 size=700x301
2026-12-03 18:41:47 UTC  CROP  P16 P16_c01.jpg scan_box=518,1250,685,1362 size=700x469
2026-12-03 18:41:47 UTC  CROP  P18 P18_c01.jpg scan_box=1057,1876,1389,1975 size=700x209
2026-12-03 18:42:39 UTC  CROP  X01 X01_c01.jpg scan_box=918,793,984,848 size=700x583 on=G02
2026-12-03 18:42:39 UTC  READINGS  places=8 letters=8 seen_sha256=096b22f148d178015155cead4beab9e29893d9935a7032eb2cd645b2779c77ef
2026-12-03 18:43:03 UTC  CROP  P18 P18_c02.jpg scan_box=1325,1883,1392,1954 size=661x700
2026-12-03 18:43:54 UTC  APPLY  places=8 changed=7 page_sha256=e371773ce94eacf73b272b897ad9a372cef9d8ceee47b9bddb02f1cd4fcaaeef answers_sha256=a5b62da2c80f759038a42889489f868d26f4b830736e269dc94742abcb2212e1 unknown_commands=0
2026-12-03 18:43:54 UTC  DONE  all conditions hold
```

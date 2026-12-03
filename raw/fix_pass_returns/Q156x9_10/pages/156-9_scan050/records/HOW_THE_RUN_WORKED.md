# How the run worked: Q156x9_10_156-9_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_10_156-9_050

Page: cote 156-9, scan 50. Written by tools/done.py from out/progress.log, 2026-12-03 15:07:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 5 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:00:04 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=18
2026-12-03 15:01:57 UTC  CROP  P01 P01_c01.jpg scan_box=1396,148,1629,251 size=700x309
2026-12-03 15:01:57 UTC  CROP  P02 P02_c01.jpg scan_box=535,322,849,425 size=700x230
2026-12-03 15:01:58 UTC  CROP  P03 P03_c01.jpg scan_box=259,642,665,709 size=700x116
2026-12-03 15:01:58 UTC  CROP  P04 P04_c01.jpg scan_box=670,640,742,717 size=655x700
2026-12-03 15:01:58 UTC  CROP  P05 P05_c01.jpg scan_box=1187,615,1532,746 size=700x266
2026-12-03 15:01:58 UTC  CROP  P06 P06_c01.jpg scan_box=259,695,531,769 size=700x190
2026-12-03 15:01:59 UTC  CROP  P07 P07_c01.jpg scan_box=632,710,772,763 size=700x265
2026-12-03 15:01:59 UTC  CROP  P08 P08_c01.jpg scan_box=955,691,1171,761 size=700x227
2026-12-03 15:01:59 UTC  CROP  P09 P09_c01.jpg scan_box=597,849,1009,963 size=700x194
2026-12-03 15:01:59 UTC  CROP  P09 P09_c02.jpg scan_box=1007,969,1406,1078 size=700x191
2026-12-03 15:01:59 UTC  CROP  P09 P09_c03.jpg scan_box=1400,974,1647,1079 size=700x298
2026-12-03 15:02:00 UTC  CROP  P09 P09_c04.jpg scan_box=1176,1072,1646,1220 size=700x220
2026-12-03 15:02:00 UTC  CROP  P10 P10_c01.jpg scan_box=820,1184,1144,1271 size=700x188
2026-12-03 15:02:00 UTC  CROP  P11 P11_c01.jpg scan_box=540,1357,650,1462 size=700x668
2026-12-03 15:02:00 UTC  CROP  P11 P11_c02.jpg scan_box=1229,1328,1657,1462 size=700x219
2026-12-03 15:02:00 UTC  CROP  P12 P12_c01.jpg scan_box=950,1548,1302,1688 size=700x278
2026-12-03 15:02:01 UTC  CROP  P14 P14_c01.jpg scan_box=574,1890,904,1978 size=700x187
2026-12-03 15:02:01 UTC  CROP  P15 P15_c01.jpg scan_box=953,1889,1155,1985 size=700x333
2026-12-03 15:02:01 UTC  CROP  P16 P16_c01.jpg scan_box=382,1976,939,2064 size=700x111
2026-12-03 15:02:01 UTC  CROP  P17 P17_c01.jpg scan_box=1209,1977,1329,2065 size=700x513
2026-12-03 15:02:02 UTC  CROP  P18 P18_c01.jpg scan_box=464,2139,543,2228 size=621x700
2026-12-03 15:03:22 UTC  READINGS  places=17 letters=30 seen_sha256=28147879a32a1ec9f80aa2366fe16e04fc59d54be43d50fdff3864d77768baf5
2026-12-03 15:07:57 UTC  APPLY  places=17 changed=12 page_sha256=58547b8c437fa21859cc46292ce8e1a22b9737f58973e6b785c0229cd41cd216 answers_sha256=a75d553707d88669a0b525fc8f802a64f44c485a81d79d2442a7863c0bcf010a unknown_commands=0
2026-12-03 15:07:57 UTC  DONE  all conditions hold
```

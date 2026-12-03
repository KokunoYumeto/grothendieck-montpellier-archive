# How the run worked: Q157x3_29_157-3_146

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_29_157-3_146

Page: cote 157-3, scan 146. Written by tools/done.py from out/progress.log, 2026-12-03 20:14:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:12:34 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=18
2026-12-03 20:12:44 UTC  CROP  P03 P03_c01.jpg scan_box=406,446,661,558 size=700x307
2026-12-03 20:12:44 UTC  CROP  P04 P04_c01.jpg scan_box=277,542,654,642 size=700x186
2026-12-03 20:12:44 UTC  CROP  P05 P05_c01.jpg scan_box=1082,486,1284,606 size=700x416
2026-12-03 20:12:44 UTC  CROP  P05 P05_c02.jpg scan_box=1277,423,1570,540 size=700x280
2026-12-03 20:12:44 UTC  CROP  P06 P06_c01.jpg scan_box=575,616,876,734 size=700x274
2026-12-03 20:12:44 UTC  CROP  P07 P07_c01.jpg scan_box=1369,574,1512,650 size=700x372
2026-12-03 20:12:44 UTC  CROP  P10 P10_c01.jpg scan_box=575,963,743,1051 size=700x367
2026-12-03 20:12:45 UTC  CROP  P13 P13_c01.jpg scan_box=295,1824,415,1890 size=700x385
2026-12-03 20:12:45 UTC  CROP  P15 P15_c01.jpg scan_box=896,1912,1058,2035 size=700x531
2026-12-03 20:12:45 UTC  CROP  P16 P16_c01.jpg scan_box=1473,1895,1632,1988 size=700x409
2026-12-03 20:12:45 UTC  CROP  P17 P17_c01.jpg scan_box=778,2041,937,2128 size=700x383
2026-12-03 20:12:45 UTC  CROP  X01 X01_c01.jpg scan_box=1034,1655,1224,1735 size=700x295 on=G04
2026-12-03 20:13:01 UTC  READINGS  places=10 letters=10 seen_sha256=711c7d2be10e319757ea490df9068e99da0d5d61d743e8b3a9bd2e8a1da7d8e9
2026-12-03 20:13:18 UTC  CROP  P11 P11_c01.jpg scan_box=432,1332,638,1425 size=700x316
2026-12-03 20:13:18 UTC  CROP  P09 P09_c01.jpg scan_box=288,823,740,954 size=700x203 on=G02
2026-12-03 20:13:55 UTC  APPLY  places=10 changed=9 page_sha256=2e96ef1912d3af3b9a741eac3be92389d48d561a3cfbcc13cf6c1286db9c9cdb answers_sha256=07346ec2f82d75e7b273ca1c5f9f5e3d1fe8b562bcbcb4a4f345b93dabb6a135 unknown_commands=0
2026-12-03 20:13:55 UTC  DONE  all conditions hold
2026-12-03 20:14:15 UTC  APPLY  places=10 changed=8 page_sha256=7f3db1c6d0c16683180c512b015c1a9af840c55c02e8c9802235307d437fcecc answers_sha256=28ec9148239762a2c42ad4ab2dbca7a6fede7c72e0e17436c54cfb8033db4e2e unknown_commands=0
2026-12-03 20:14:15 UTC  DONE  all conditions hold
2026-12-03 20:14:28 UTC  DONE  all conditions hold
```

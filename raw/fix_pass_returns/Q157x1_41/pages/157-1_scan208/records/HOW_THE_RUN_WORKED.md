# How the run worked: Q157x1_41_157-1_208

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_41_157-1_208

Page: cote 157-1, scan 208. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:50:37 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=25
2026-12-03 15:52:06 UTC  CROP  P02 P02_c01.jpg scan_box=1274,307,1542,394 size=700x227
2026-12-03 15:52:06 UTC  CROP  P03 P03_c01.jpg scan_box=609,402,740,474 size=700x385
2026-12-03 15:52:07 UTC  CROP  P05 P05_c01.jpg scan_box=843,615,955,717 size=700x638
2026-12-03 15:52:07 UTC  CROP  P08 P08_c01.jpg scan_box=423,935,521,1018 size=700x593
2026-12-03 15:52:07 UTC  CROP  P11 P11_c01.jpg scan_box=385,1139,508,1211 size=700x410
2026-12-03 15:52:07 UTC  CROP  P12 P12_c01.jpg scan_box=613,1131,717,1211 size=700x538
2026-12-03 15:52:08 UTC  CROP  P15 P15_c01.jpg scan_box=1423,1523,1525,1606 size=700x570
2026-12-03 15:52:08 UTC  CROP  P21 P21_c01.jpg scan_box=750,1916,952,2013 size=700x336
2026-12-03 15:52:08 UTC  CROP  P21 P21_c02.jpg scan_box=422,1953,764,2058 size=700x215
2026-12-03 15:52:09 UTC  CROP  P22 P22_c01.jpg scan_box=847,1953,1068,2081 size=700x405
2026-12-03 15:52:09 UTC  CROP  P23 P23_c01.jpg scan_box=1365,1933,1659,2039 size=700x252
2026-12-03 15:52:10 UTC  CROP  P14 P14_c01.jpg scan_box=819,1339,947,1544 size=437x700 on=G02
2026-12-03 15:53:57 UTC  READINGS  places=10 letters=10 seen_sha256=a0616d1c7c457a3464c53b10e290d820da0f8aa1cf2b8cd3dfd4fcf4445b8802
2026-12-03 15:55:59 UTC  CROP  P13 P13_c01.jpg scan_box=871,1088,973,1217 size=553x700 on=G02
2026-12-03 15:57:19 UTC  APPLY  places=10 changed=8 page_sha256=65709a2d45c9ae47fa2f8718c82bb7b9f8958a5264e5de91336fbe0775d13fa9 answers_sha256=b781c9914bfa2057024c96b267cc149d43df9bfd2a6ec4012dec60e4826f06a5 unknown_commands=0
2026-12-03 15:57:19 UTC  DONE  all conditions hold
```

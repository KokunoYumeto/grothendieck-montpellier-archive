# How the run worked: Q157x4_67_157-4_336

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_67_157-4_336

Page: cote 157-4, scan 336. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:29 UTC.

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
| INK | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:35:00 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=18
2026-12-03 15:35:44 UTC  CROP  P03 P03_c01.jpg scan_box=634,485,896,577 size=700x246
2026-12-03 15:35:44 UTC  CROP  P04 P04_c01.jpg scan_box=279,609,456,692 size=700x328
2026-12-03 15:35:44 UTC  CROP  P06 P06_c01.jpg scan_box=641,753,1176,863 size=700x144
2026-12-03 15:35:45 UTC  CROP  P10 P10_c01.jpg scan_box=738,1336,863,1450 size=700x638
2026-12-03 15:35:45 UTC  CROP  P11 P11_c01.jpg scan_box=579,1418,932,1531 size=700x224
2026-12-03 15:35:45 UTC  CROP  P12 P12_c01.jpg scan_box=811,1590,1326,1680 size=700x122
2026-12-03 15:35:45 UTC  CROP  P13 P13_c01.jpg scan_box=648,1687,1104,1801 size=700x175
2026-12-03 15:35:46 UTC  CROP  P13 P13_c02.jpg scan_box=1142,1632,1667,1779 size=700x196
2026-12-03 15:35:46 UTC  CROP  P14 P14_c01.jpg scan_box=1121,1753,1393,1842 size=700x229
2026-12-03 15:35:46 UTC  CROP  P18 P18_c01.jpg scan_box=1105,2118,1376,2229 size=700x287
2026-12-03 15:35:47 UTC  CROP  P19 P19_c01.jpg scan_box=25,1117,545,1650 size=683x700 on=G02
2026-12-03 15:35:47 UTC  CROP  P19 P19_c02.jpg scan_box=59,1337,368,1610 size=700x618 on=G02
2026-12-03 15:37:48 UTC  READINGS  places=10 letters=10 seen_sha256=07e3224ab22d50222bc98a5fa32655c221b36e9aa48fbd0836e2abe4b7df6dde
2026-12-03 15:39:43 UTC  CROP  X01 X01_c01.jpg scan_box=288,1394,373,1448 size=700x445 on=G02
2026-12-03 15:41:19 UTC  APPLY  places=10 changed=9 page_sha256=432bc725eb0ea6dde171ace1c3b39aa7c49608c9819c39dd42c5afe2de524bc8 answers_sha256=4cceed53b47a6bcb66be8be688b5df6adcd8a6740876df53749a0f55f233f9d9 unknown_commands=0
2026-12-03 15:41:19 UTC  DONE  all conditions hold
2026-12-03 15:57:29 UTC  DONE  all conditions hold
```

# How the run worked: R83_05_83_078

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R83_05_83_078

Page: cote 83, scan 78. Written by tools/done.py from out/progress.log, 2026-12-01 18:15:37 UTC.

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
| a letter | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:51:22 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=8
2026-12-01 17:51:59 UTC  CROP  P05 P05_c01.jpg scan_box=77,126,243,200 size=700x312
2026-12-01 17:52:00 UTC  CROP  P06 P06_c01.jpg scan_box=77,291,895,467 size=700x151
2026-12-01 17:52:00 UTC  CROP  P09 P09_c01.jpg scan_box=294,797,755,932 size=700x205
2026-12-01 17:52:00 UTC  CROP  P09 P09_c02.jpg scan_box=1123,794,1378,901 size=700x294
2026-12-01 17:52:01 UTC  CROP  P12 P12_c01.jpg scan_box=1432,1072,1626,1187 size=700x415
2026-12-01 17:52:01 UTC  CROP  P13 P13_c01.jpg scan_box=220,1305,925,1408 size=700x102
2026-12-01 17:52:02 UTC  CROP  P14 P14_c01.jpg scan_box=605,1362,1274,1486 size=700x130
2026-12-01 17:52:02 UTC  CROP  P16 P16_c01.jpg scan_box=518,1744,740,1825 size=700x255
2026-12-01 17:52:03 UTC  CROP  P17 P17_c01.jpg scan_box=154,1803,727,1986 size=700x224
2026-12-01 17:52:46 UTC  READINGS  places=8 letters=16 seen_sha256=afdf5fbe00e4fde1717e9cecdd5f049bc48cd224ca15c024f5950fd0c8fc6c3e
2026-12-01 17:53:38 UTC  CROP  P16 P16_c02.jpg scan_box=717,1733,1050,1816 size=700x174
2026-12-01 17:54:14 UTC  APPLY  places=8 changed=2 page_sha256=63ce659ff12e010b2956aeee157ff9089195bf624c3906b725ecac6d37ace0db answers_sha256=ffd12f06aaa39ce88c16e8dcdeca576c98fc2d618ca041b8996f2e936e8bafd2 unknown_commands=0
2026-12-01 17:54:15 UTC  DONE  all conditions hold
2026-12-01 18:15:37 UTC  DONE  all conditions hold
```

# How the run worked: Q14_11_14_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_11_14_034

Page: cote 14, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 12:39:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:15:25 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=16
2026-12-02 12:16:19 UTC  CROP  P01 P01_c01.jpg scan_box=311,59,403,130 size=700x540
2026-12-02 12:16:19 UTC  CROP  P04 P04_c01.jpg scan_box=1285,524,1476,585 size=700x224
2026-12-02 12:16:19 UTC  CROP  P05 P05_c01.jpg scan_box=479,716,584,820 size=700x693
2026-12-02 12:16:19 UTC  CROP  P07 P07_c01.jpg scan_box=252,1144,547,1236 size=700x218
2026-12-02 12:16:20 UTC  CROP  P08 P08_c01.jpg scan_box=621,1222,928,1308 size=700x196
2026-12-02 12:16:20 UTC  CROP  P09 P09_c01.jpg scan_box=1102,1295,1416,1369 size=700x165
2026-12-02 12:16:20 UTC  CROP  P10 P10_c01.jpg scan_box=280,1627,605,1732 size=700x226
2026-12-02 12:16:20 UTC  CROP  P11 P11_c01.jpg scan_box=1233,1583,1521,1670 size=700x211
2026-12-02 12:16:20 UTC  CROP  P12 P12_c01.jpg scan_box=258,1749,420,1842 size=700x402
2026-12-02 12:16:21 UTC  CROP  P13 P13_c01.jpg scan_box=614,1672,960,1792 size=700x243
2026-12-02 12:16:21 UTC  CROP  P14 P14_c01.jpg scan_box=270,1945,590,2036 size=700x199
2026-12-02 12:17:03 UTC  CROP  P09 P09_c02.jpg scan_box=446,1414,924,1508 size=700x138
2026-12-02 12:17:03 UTC  CROP  X01 X01_c01.jpg scan_box=250,1047,635,1128 size=700x147 on=G04
2026-12-02 12:17:33 UTC  READINGS  places=11 letters=21 seen_sha256=966453a2a574dfaba8aa59baffa85498ea6d1522c66c5de05c528df388a0fb23
2026-12-02 12:20:08 UTC  APPLY  places=11 changed=4 page_sha256=3b4874d63fe35a90634e60627238a223778c76cf424a8793e50a3c00cfd78897 answers_sha256=6ee694517961fbb14e870e8b290711bab05c969e23179582486c0d6bc59adbe6 unknown_commands=0
2026-12-02 12:20:08 UTC  DONE  all conditions hold
2026-12-02 12:38:33 UTC  APPLY  places=11 changed=4 page_sha256=3b4874d63fe35a90634e60627238a223778c76cf424a8793e50a3c00cfd78897 answers_sha256=6635dfa3a8fa1c02d6394bbb055e3fd529498c0cae78c5682e42096e93d9a455 unknown_commands=0
2026-12-02 12:38:33 UTC  DONE  all conditions hold
2026-12-02 12:39:42 UTC  DONE  all conditions hold
```

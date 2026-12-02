# How the run worked: Q76_05_76_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_05_76_027

Page: cote 76, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 12:57:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:29:48 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=22
2026-12-02 12:31:01 UTC  CROP  P02 P02_c01.jpg scan_box=538,255,736,347 size=700x325
2026-12-02 12:31:01 UTC  CROP  P04 P04_c01.jpg scan_box=758,327,1463,427 size=700x99
2026-12-02 12:31:02 UTC  CROP  P06 P06_c01.jpg scan_box=247,535,673,650 size=700x189
2026-12-02 12:31:02 UTC  CROP  P10 P10_c01.jpg scan_box=611,851,817,950 size=700x336
2026-12-02 12:31:02 UTC  CROP  P10 P10_c02.jpg scan_box=827,855,1035,957 size=700x343
2026-12-02 12:31:02 UTC  CROP  P11 P11_c01.jpg scan_box=757,932,923,999 size=700x283
2026-12-02 12:31:02 UTC  CROP  P11 P11_c02.jpg scan_box=850,983,1281,1061 size=700x127
2026-12-02 12:31:02 UTC  CROP  P16 P16_c01.jpg scan_box=1435,1557,1574,1629 size=700x363
2026-12-02 12:31:03 UTC  CROP  P16 P16_c02.jpg scan_box=286,1703,431,1800 size=700x468
2026-12-02 12:31:03 UTC  CROP  P21 P21_c01.jpg scan_box=332,2003,884,2141 size=700x175
2026-12-02 12:31:03 UTC  CROP  P21 P21_c02.jpg scan_box=613,2122,988,2210 size=700x164
2026-12-02 12:31:03 UTC  CROP  P03 P03_c01.jpg scan_box=1312,255,1497,332 size=700x291 on=G01
2026-12-02 12:31:53 UTC  READINGS  places=7 letters=13 seen_sha256=600646dd6f08cc9f9999dc915cd6c2f0d17e3968aa952389f1abfc7b182dd072
2026-12-02 12:33:35 UTC  APPLY  places=7 changed=4 page_sha256=49d00344d389cf387874c28dedc8cd5f4d0781bc1639f9fa7edc0b3acb5593e8 answers_sha256=e913bcd995c718e26ddf9ccba72563cddb42d022156f4ee510f6e5eaeff06603 unknown_commands=0
2026-12-02 12:33:35 UTC  DONE  all conditions hold
2026-12-02 12:56:05 UTC  APPLY  places=7 changed=4 page_sha256=49d00344d389cf387874c28dedc8cd5f4d0781bc1639f9fa7edc0b3acb5593e8 answers_sha256=c521194aea8dfba1afbca8042cf41dd102b8ddbbbf86a6f98837c3d6bb71dcf5 unknown_commands=0
2026-12-02 12:56:05 UTC  DONE  all conditions hold
2026-12-02 12:57:33 UTC  DONE  all conditions hold
```

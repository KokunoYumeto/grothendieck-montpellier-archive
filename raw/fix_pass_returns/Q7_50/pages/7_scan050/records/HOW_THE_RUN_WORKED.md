# How the run worked: Q7_50_7_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q7_50_7_050

Page: cote 7, scan 50. Written by tools/done.py from out/progress.log, 2026-12-02 11:59:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:42:24 UTC  PLACES  places=9 pictures=2 his=0 placed_by_map=11
2026-12-02 11:43:11 UTC  CROP  P01 P01_c01.jpg scan_box=235,196,426,288 size=700x337
2026-12-02 11:43:11 UTC  CROP  P02 P02_c01.jpg scan_box=690,197,886,275 size=700x279
2026-12-02 11:43:11 UTC  CROP  P03 P03_c01.jpg scan_box=1189,200,1664,301 size=700x149
2026-12-02 11:43:11 UTC  CROP  P04 P04_c01.jpg scan_box=197,294,448,402 size=700x301
2026-12-02 11:43:12 UTC  CROP  P05 P05_c01.jpg scan_box=256,519,503,599 size=700x227
2026-12-02 11:43:12 UTC  CROP  P06 P06_c01.jpg scan_box=1494,503,1667,637 size=700x542
2026-12-02 11:43:12 UTC  CROP  P08 P08_c01.jpg scan_box=372,1073,478,1150 size=700x508
2026-12-02 11:43:12 UTC  CROP  P10 P10_c01.jpg scan_box=912,1033,1183,1109 size=700x196
2026-12-02 11:43:13 UTC  CROP  P11 P11_c01.jpg scan_box=480,1184,787,1274 size=700x205
2026-12-02 11:43:55 UTC  READINGS  places=9 letters=18 seen_sha256=26851eb9fccb0361fd5f1231dae67110f3018e0d5715f13e9bca6e69eac047ff
2026-12-02 11:44:58 UTC  APPLY  places=9 changed=2 page_sha256=5517ced67b00dd97fc0aa8ad41aeadef5a9814ea4b7e7aca260e8d6799bb65c3 answers_sha256=0f01bc8a67df3e3a76d62f5e53a18828ba3a469e83250290d5105ad36cb43bca unknown_commands=0
2026-12-02 11:44:58 UTC  DONE  all conditions hold
2026-12-02 11:59:04 UTC  DONE  all conditions hold
```

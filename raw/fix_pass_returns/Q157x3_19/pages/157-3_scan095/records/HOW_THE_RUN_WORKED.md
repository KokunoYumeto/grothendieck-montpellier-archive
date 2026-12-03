# How the run worked: Q157x3_19_157-3_095

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_19_157-3_095

Page: cote 157-3, scan 95. Written by tools/done.py from out/progress.log, 2026-12-03 16:31:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 3 |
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
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:03:19 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=19
2026-12-03 16:04:48 UTC  CROP  P01 P01_c01.jpg scan_box=544,221,725,303 size=700x317
2026-12-03 16:04:48 UTC  CROP  P04 P04_c01.jpg scan_box=521,415,880,538 size=700x240
2026-12-03 16:04:48 UTC  CROP  P04 P04_c02.jpg scan_box=627,518,879,625 size=700x297
2026-12-03 16:04:48 UTC  CROP  P05 P05_c01.jpg scan_box=1420,606,1637,734 size=700x413
2026-12-03 16:04:49 UTC  CROP  P06 P06_c01.jpg scan_box=1003,774,1308,863 size=700x204
2026-12-03 16:04:49 UTC  CROP  P09 P09_c01.jpg scan_box=760,996,912,1060 size=700x295
2026-12-03 16:04:49 UTC  CROP  P11 P11_c01.jpg scan_box=656,1334,1037,1445 size=700x204
2026-12-03 16:04:49 UTC  CROP  P15 P15_c01.jpg scan_box=634,2000,1295,2183 size=700x194
2026-12-03 16:04:50 UTC  CROP  P15 P15_c02.jpg scan_box=1372,1951,1662,2136 size=700x447
2026-12-03 16:04:50 UTC  CROP  P18 P18_c01.jpg scan_box=939,2250,1080,2313 size=700x313
2026-12-03 16:04:50 UTC  CROP  P19 P19_c01.jpg scan_box=1401,2230,1535,2295 size=700x340
2026-12-03 16:04:50 UTC  CROP  P20 P20_c01.jpg scan_box=17,744,196,896 size=700x594
2026-12-03 16:04:51 UTC  CROP  P20 P20_c02.jpg scan_box=12,955,216,1159 size=700x700
2026-12-03 16:05:49 UTC  CROP  P20 P20_c03.jpg scan_box=0,988,247,1263 size=629x700 on=page.jpg
2026-12-03 16:06:39 UTC  READINGS  places=10 letters=10 seen_sha256=103353ef9381d6d62ffe4b9739a93a56df1bdace147b5d8532f9fb1839c88c5e
2026-12-03 16:08:25 UTC  CROP  X01 X01_c01.jpg scan_box=598,1522,1005,1634 size=700x193 on=G03
2026-12-03 16:08:25 UTC  CROP  X02 X02_c01.jpg scan_box=664,1625,956,1741 size=700x278 on=G03
2026-12-03 16:08:25 UTC  CROP  X03 X03_c01.jpg scan_box=235,2243,742,2333 size=700x124 on=G04
2026-12-03 16:12:02 UTC  APPLY  places=10 changed=11 page_sha256=29de7faef1d5ffb5619095d2fd23c819e0c9841d868eb16dfe6c111351d3970f answers_sha256=c490414af144bae4dc941b7331ad3325565b8a634a1c19b80116ce1a5e82246a unknown_commands=1
2026-12-03 16:12:02 UTC  DONE  all conditions hold
2026-12-03 16:13:13 UTC  APPLY  places=10 changed=11 page_sha256=9e4780e91aac44911c37281630f86b1c303c75e378fca6b50f0cc3aa09d1f719 answers_sha256=bbfa88ac306adc72185cd66ba135beb34706f0702a7330c4b12df19baab9df01 unknown_commands=0
2026-12-03 16:13:13 UTC  DONE  all conditions hold
2026-12-03 16:23:20 UTC  APPLY  places=10 changed=11 page_sha256=9e4780e91aac44911c37281630f86b1c303c75e378fca6b50f0cc3aa09d1f719 answers_sha256=d64f8db8c61f620a05b7b1611614faa195c59d13adaa9b3f9a081bfe00fd43b0 unknown_commands=0
2026-12-03 16:23:20 UTC  DONE  all conditions hold
2026-12-03 16:31:50 UTC  DONE  all conditions hold
```

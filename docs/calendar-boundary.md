# Which day does midnight belong to?

The [validation history](validation.md#calendrical-candidate) records an earlier
revision silently advancing the date for `24:00:00`. This example runs the
[public REV02 prototype](../calendrical/02_candidate/d_calendar_candidate_rev02.py).
It checks whether the clock rejects that spelling while accepting the next
day's `00:00:00`. The earlier revision is outside this replay.

Run from the repository root with Python 3.10+ and the standard library.

```sh
python3 -B -m examples.calendar_boundary
python3 -B -m unittest discover -s tests -p test_calendar_boundary.py -v
```

| Case | Input | Expected | Observed on REV02 |
| --- | --- | --- | --- |
| CAL-BEFORE | `2000-02-04T23:59:59+08:00` | 壬辰 | 壬辰 |
| CAL-24 | `2000-02-04T24:00:00+08:00` | Clock format error | Clock format error |
| CAL-NEXT | `2000-02-05T00:00:00+08:00` | 癸巳 | 癸巳 |
| CAL-UTC | `2000-02-04T16:00:00+00:00` | 癸巳 | 癸巳 |

## Check the day by hand

The [public vectors](../calendrical/03_reference/d_calendar_vectors.json)
give 7 January 2000 as 甲子, day zero in `wp05.m01_day_anchor`.
The policy `UTC8_JIE_00_DAY_23_RAT_SAME_DAY` keeps 23:59:59 on its civil
date and changes the day at midnight in UTC+08.

1. From 7 January to 4 February, count `31 − 7 + 4 = 28` days.
2. Count from zero in the ten stems `甲乙丙丁戊己庚辛壬癸` and twelve branches
   `子丑寅卯辰巳午未申酉戌亥`. The remainders of 28 divided by 10 and 12 are
   8 and 4, giving 壬辰. For 29 they are 9 and 5, giving 癸巳.
3. Add eight hours to 16:00 UTC on 4 February. This reaches the same
   midnight as CAL-NEXT, so both spellings must give 癸巳.

## Read the result

Compare the [saved JSON](replays/calendar-boundary.json) with a fresh run. The [example](../examples/calendar_boundary.py) prints the common policy,
the supplied solar terms from `wp05.m01_jie` and each input, expectation,
actual result and match flag. CAL-24 passes only for the specific clock
`ValueError` shown in the output. A day value or a different error fails
the comparison. Exit code 0 means all four matched. A mismatch returns 1.

The output includes SHA-256 hashes of the example, prototype and vector file.
The [tests](../tests/test_calendar_boundary.py) compare the latter two against
`staged_sha256` in the [source manifest](../SOURCE_MANIFEST.json).
The calculation checks only the day returned by `pillars` under this policy.
It assumes the supplied anchor and term table and makes no determination
about other rollover conventions or historical calendars.

## 中文摘要

本例用公开的 REV02 检查东八区零点换日。以 2000 年 1 月 7 日甲子为起点，
2 月 4 日 23:59:59 仍属壬辰，次日 00:00:00 转为癸巳。
同一时刻用 UTC 表示，结果也应为癸巳。输入 `24:00:00` 必须触发指定的时钟格式错误。
本例只核对给定规则下的日柱，沿用公开锚点和节气表，未运行旧版程序。

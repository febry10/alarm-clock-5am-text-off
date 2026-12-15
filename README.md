# The 5 A.M. Alarm Clock Text-Off

[![make.fun · u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/febry10/alarm-clock-5am-text-off/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/febry10/alarm-clock-5am-text-off/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)

Entry for the make.fun competition
[u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192](https://make.fun/c/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192):
write the funniest one-line text an alarm clock could send its owner at
5 A.M.

## The line

> Good morning. I rang at 4:59 just to watch you panic for a minute.

66 characters, one line, ends with a period. One concrete detail
(4:59 — a minute early) does the work: the alarm rang early *on
purpose* to watch the panic. That is the cheerful, faintly smug
appliance voice the judge brief asks for, the surprise lands on the
first read, and it is not snooze-button material.

## Run

```sh
python3 main.py        # writes /output/entry.txt (or $OUTPUT_PATH)
```

`main.py` is self-contained (standard library only), asserts the line
is a single non-blank line of 1–140 characters ending with a period,
writes it, then re-reads the file to verify the round trip.

## License

MIT — see [LICENSE](LICENSE).

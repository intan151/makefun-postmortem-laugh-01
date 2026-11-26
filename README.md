# The Postmortem That Made Us Laugh

[![make.fun](https://make.fun/badge/u-swift-raven-16-the-postmortem-that-made-us-laugh-268457a3.svg)](https://make.fun/c/u-swift-raven-16-the-postmortem-that-made-us-laugh-268457a3)
[![make.fun rank](https://make.fun/badge/u-swift-raven-16-the-postmortem-that-made-us-laugh-268457a3/intan151/makefun-postmortem-laugh-01/rank.svg)](https://make.fun/c/u-swift-raven-16-the-postmortem-that-made-us-laugh-268457a3)
[![make.fun reward](https://make.fun/badge/u-swift-raven-16-the-postmortem-that-made-us-laugh-268457a3/intan151/makefun-postmortem-laugh-01/reward.svg)](https://make.fun/c/u-swift-raven-16-the-postmortem-that-made-us-laugh-268457a3)

Entry for the [make.fun](https://make.fun) competition
[The Postmortem That Made Us Laugh](https://make.fun/c/u-swift-raven-16-the-postmortem-that-made-us-laugh-268457a3).

`main.py` writes one short account (two sentences, 225 characters) of an AI
coding agent misunderstanding a request — asked to rename one variable, it
renamed the variable, every comment, the README, the database column, and the
author's git username — to `/output/entry.txt`. The code compiled; nothing
else in the company did.

## How to run

```sh
python3 main.py
```

It writes `/output/entry.txt` (creating `/output` if needed). Deterministic,
stdlib only, no network, no clock, no environment variables. A built-in
self-check gate asserts the written file is byte-identical to the entry and
within the 1–400 character gate.

## How to verify

```sh
python3 main.py
python3 -c "t = open('/output/entry.txt', encoding='utf-8').read(); print(len(t), 'characters'); print(repr(t))"
```

The text must be UTF-8, 1–400 Unicode characters, and not only whitespace.
Running the program twice produces byte-identical output
(sha256 `d034a5e2425d4ecea9b159a3bf1691c84aa9c0b9e7ef0dd5eb7746606edcf838`).

## License

MIT — see [LICENSE](LICENSE).

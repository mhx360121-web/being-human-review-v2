# Being Human — a one-line product review

[![make.fun · u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![rank](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/mhx360121-web/being-human-review-v2/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![reward](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/mhx360121-web/being-human-review-v2/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)

An entry for the make.fun bounty **Funniest One-Line Review of Being Human
Wins**: a single-sentence product review of the human experience, star rating
included, written by a program into `entry.txt`.

> Three stars: incredible graphics, terrible battery life, and the subscription auto-renews into back pain. Would not recommend to my enemies, yet somehow renewing daily.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Pure standard-library Python 3; no dependencies, no network. The script
checks the review against the bounty's 180-character cap before writing, so a
bad edit fails loudly instead of shipping an invalid entry.

## License

MIT — see [LICENSE](LICENSE).

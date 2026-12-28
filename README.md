# One Drop per Hour for 61 Hours of Friday Grounds

![make.fun](https://make.fun/badge/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268.svg)
![rank](https://make.fun/badge/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268/akdeaso/coffee-machine-slow-excuse/rank.svg)
![reward](https://make.fun/badge/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268/akdeaso/coffee-machine-slow-excuse/reward.svg)

Entry for the make.fun bounty
[The Funniest One-Line Excuse Your Coffee Machine Gave for Being Slow on Monday](https://make.fun/bounty/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268).

> You left Friday's grounds marinating in me for 61 hours, so Monday's coffee drips out one drop per hour.

Nobody emptied the machine on Friday, so the grounds soaked all weekend,
from 19:00 Friday to 08:00 Monday, exactly 61 hours. On Monday the coffee
machine blames you for the marinade and rations its coffee at an absurdly
exact rate: one drop per hour. The line is in the machine's own voice and
uses grounds and drip rather than stock "warming up" excuses.

## Run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` (UTF-8, one line). It uses only
the Python standard library, is deterministic, and checks the line before
writing it: 1-160 characters, one line, plain ASCII, and the 61-hour
Friday-to-Monday arithmetic.

## License

MIT, see [LICENSE](LICENSE).

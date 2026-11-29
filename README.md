# Multi-Agent Trading Simulation

A small simulation of a trading desk built as a chain of agents that pass structured
messages to each other, in the style of multi-agent LLM trading frameworks. Research
project at UNC Chapel Hill (advisor: Prof. Zhengwu Zhang).

The question is architectural: how does a decision move through a chain of specialised
agents, and what happens to the decisions when one role is removed, merged or added?

## Two parts

**`design/`: the agent roles and four architecture experiments**

LLM-driven versions of each role (Analyst, Bullish / Bearish Researcher, Trader, Risk Manager,
Fund Manager), written against a generic `llm.generate(prompt)` interface, plus four experiments
on the chain itself (comments in Chinese):

| File | Experiment |
|---|---|
| `Experiment_1.py` | remove the Risk Manager: how do recommendations change across volatility levels when nobody scales back confidence? |
| `Experiment_2.py` | merge Researcher and Trader into one Decision agent: is the intermediate step only repeating information? |
| `Experiment_3.py` | add a Compliance agent after the Fund Manager |
| `Experiment_4.py` | add a Learning agent that records past decisions and adjusts parameters |

No real LLM is called: Experiment 2 uses a stand-in (`DummyLLM`), and Experiments 1 and 4 use
rule-based logic.

**`simulator/`: an end-to-end backtest of the chain**

A rule-based version of the same chain, run on daily prices so that every message and trade
can be logged and inspected:

```
TechnicalAnalyst (5/20-day SMA)  ->  Bullish + Bearish Researcher  ->  Trader
    ->  Risk Manager  ->  Fund Manager (final approval)  ->  Broker (fees, P&L)
```

- Every message is a structured record (sender, receiver, intent, content, action, confidence)
  written to `logs/<ticker>_messages.jsonl`; every trade goes to `logs/<ticker>_trades.csv`.
- The broker charges a 0.1% fee per trade and tracks average cost and realised P&L.
- Position limit: at most 2 shares, traded one share at a time, from $10,000 starting cash.
- Baselines: buy-and-hold and a full-in / full-out SMA(5, 20) crossover (`baselines.py`).
- Metrics: final value, total return, annualised Sharpe ratio, maximum drawdown (`evaluator.py`).

## Results

Five tickers, 2024-01-01 to 2024-03-29 (`results/summary_all.csv`):

| Ticker | Final value | Total return % | Sharpe | Max drawdown % |
|---|---:|---:|---:|---:|
| AAPL | 10,001.51 | 0.02 | 0.88 | 0.02 |
| NVDA | 10,056.01 | 0.56 | 3.29 | 0.14 |
| MSFT | 10,002.27 | 0.02 | 0.09 | 0.47 |
| META | 10,184.86 | 1.85 | 1.97 | 0.56 |
| GOOGL | 10,013.20 | 0.13 | 1.57 | 0.12 |

Baselines on AAPL over the same period (`results/baselines_AAPL.csv`):

| Strategy | Final value | Total return % | Sharpe | Max drawdown % |
|---|---:|---:|---:|---:|
| Buy and hold | 9,249.02 | -7.51 | -1.54 | 13.3 |
| SMA(5, 20) crossover | 10,177.88 | 1.78 | 2.09 | 0.54 |

**These numbers are not a like-for-like comparison.** The agent chain never holds more than two
shares, so almost all of the $10,000 stays in cash, while both baselines are fully invested.
Small returns and drawdowns for the agent chain reflect that small exposure, and its Sharpe
ratios are computed on very small daily changes. The simulator is a test bed for the message
flow, not a trading strategy.

## Running

```
cd simulator
pip install pandas numpy yfinance matplotlib
python main.py              # backtest, logs and summary table
python plot_baselines.py    # agent chain vs. baselines on AAPL
```

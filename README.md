# Options Toolkit: Implied Volatility and the S&P 500 Volatility Skew

Built a Black-Scholes pricer and three implied-volatility solvers from scratch, tested them
on 1,600+ synthetic options, then applied them to real S&P 500 option data to measure the
volatility skew.

![Volatility smile](figures/vol_smile.png)

## Key findings
- **The S&P 500 shows a strong downside skew.** Implied vol rises from ~16% at the money to
  ~33% for options betting on a 26% fall, while upside bets sit around 12–13%. The market
  prices crash risk far more heavily than Black-Scholes' constant-volatility assumption allows.
- **A safeguarded Newton solver was the best of both worlds.** On well-posed cases it matched
  bisection's 100% reliability while needing ~5× fewer iterations; pure Newton failed on 17%
  of cases by diverging to invalid volatilities.
- **Implied vol is undefined for deep in-the-money options.** When vega ≈ 0, the price barely
  depends on volatility, so no solver can recover it. This is why the smile is built from
  out-of-the-money options.

## What's inside
| Component | Description |
|---|---|
| `src/black_scholes.py` | Call/put pricer (put-call parity) and vega |
| `src/implied_vol.py` | Bisection, Newton-Raphson, and safeguarded hybrid solvers; no-arbitrage checks |
| `notebooks/01_iv_solver_tests.ipynb` | Round-trip tests and solver comparison |
| `notebooks/02_volatility_smile.ipynb` | Real S&P 500 data → implied vols → fitted smile |

## Solver comparison (well-posed cases, vega > 1e-4)
| Solver | Max error | Avg iterations | Failure rate |
|---|---|---|---|
| Bisection | 6.6e-9 | 29 | 0% |
| Hybrid | 1.3e-11 | 6 | 0% |
| Newton | 1.2e-11 | 13 | 17% |

![Solver iterations](figures/solver_iterations.png)

## Method
1. **Pricing:** Black-Scholes with continuous dividend yield. Vega verified against finite differences.
2. **Implied vol:** solve BS(σ) = market price. The hybrid takes Newton steps when they stay
   inside a known bracket, otherwise falls back to bisection, and stops on the size of the
   σ step rather than the price error (important when vega is small).
3. **Real data:** S&P 500 option chain via `yfinance`; mid prices; filtered for zero/wide
   quotes and no open interest; out-of-the-money puts below the forward and calls above it.
4. **Smile fit:** quadratic in log-moneyness k = ln(K/F).

## Limitations
- Interest rate and dividend yield are approximate constants.
- Yahoo data can be stale or incomplete, especially in the wings.
- A quadratic fit is symmetric, so it can't capture the lopsided skew in both wings.

## Next steps
- Monte Carlo pricer with convergence analysis and antithetic variates
- SVI parameterisation for a better smile fit

## How to run
```bash
pip install -r requirements.txt
```
Then open the notebooks in `notebooks/`.

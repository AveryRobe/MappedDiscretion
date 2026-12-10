import os 
from src.iterator import iterate_map
from src.maps import logistic_map, tent_map, henon_map
from src.plots import (
    plot_1d_time_series,
    plot_1d_delay_embedding,
    plot_henon_time_series,
    plot_henon_phase_portraits,
)

def main() -> None:
    os.makedirs('figures', exist_ok=True)
    logistic_params = [2.8, 3.5, 3.9]
    logistic_ts = {
        f'r = {r} (fixed point)' if r == 2.8
        else f'r = {r} (period-4)' if r == 3.5
        else f'r = {r} (chaotic)': iterate_map(logistic_map, x0=0.2, n_steps=80, transient=0, r=r)
        for r in logistic_params
    }
    logistic_embed = {
        f'r = {r}': iterate_map(logistic_map, x0=0.2, n_steps=2000, transient=500, r=r)
        for r in logistic_params
    }
    plot_1d_time_series(
        logistic_ts,
        title='Logistic map: Time series across parameter regimes ($x_0 = 0.2$)',
        ylabel=r'State $x_k$',
        save_path='figures/logistic_timeseries.png',
    )
    plot_1d_delay_embedding(
        logistic_embed,
        tau=1,
        title=r'Logistic map: Time delay embedding ($x_{k+1}$ vs. $x_k$, $\tau = 1$)',
        save_path='figures/logistic_delay.png',
    )
    tent_params = [0.8, 1.4, 1.95]
    tent_ts = {
        f'$\\mu$ = {mu} (fixed point)' if mu == 0.8
        else f'$\\mu$ = {mu} (multi band chaos)' if mu == 1.4
        else f'$\\mu$ = {mu} (full chaos)': iterate_map(tent_map, x0=0.31, n_steps=80, transient=0, mu=mu)
        for mu in tent_params
    }
    tent_embed = {
        f'$\\mu$ = {mu}': iterate_map(tent_map, x0=0.31, n_steps=2000, transient=500, mu=mu)
        for mu in tent_params
    }
    plot_1d_time_series(
        tent_ts,
        title='Tent map: Time series across parameter regimes ($x_0 = 0.31$)',
        ylabel=r'State $x_k$',
        save_path='figures/tent_timeseries.png'
    )
    plot_1d_delay_embedding(
        tent_embed, 
        tau=1,
        title=r'Tent map: Time delay embedding ($x_{k+1}$ vs. $x_k$, $\tau = 1$)',
        save_path='figures/tent_delay.png'
    )
    henon_cases = [
        ('a = 0.8, b = 0.3 (period-2 orbit)', 0.8, 0.3),
        ('a = 1.15, b = 0.3 (multi-band chaos)', 1.15, 0.3),
        ('a = 1.4, b = 0.3 (strange attractor)', 1.4, 0.3),
    ]
    henon_ts = {
        label: iterate_map(henon_map, x0=[0.1, 0.1], n_steps=100, transient=0, a=a, b=b)
        for label, a, b in henon_cases
    }
    henon_phase = {
        label.split(' (')[0]: iterate_map(henon_map, x0=[0.1, 0.1], n_steps=5000, transient=500, a=a, b=b)
        for label, a, b in henon_cases
    }
    plot_henon_time_series(
        henon_ts, 
        title='Henon map: $x_k$ time series across parameter regimes ($x_0 = 0.1, y_0 = 0.1$)',
        save_path='figures/henon_timeseries.png',
    )
    plot_henon_phase_portraits(
        henon_phase,
        title='Henon map: phase portraits ($y_k$ vs. $x_k$)',
        save_path='figures/henon_phase.png',
    )
    print('All 6 figures generated successfully in figures/.')

if __name__ == '__main__':
    main()
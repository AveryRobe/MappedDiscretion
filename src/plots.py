from typing import Dict, List, Tuple
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams['font.size'] = 11
plt.rcParams['axes.titlesize'] = 12 
plt.rcParams['axes.labelsize'] = 11 
plt.rcParams['xtick.labelsize'] = 10
plt.rcParams['ytick.labelsize'] = 10 
plt.rcParams['legend.fontsize'] = 10 


def plot_1d_time_series(
    trajectories: Dict[str, np.ndarray], 
    title: str, 
    ylabel: str,
    save_path: str,
) -> None:
    fig, axes = plt.subplots(len(trajectories), 1, figsize=(8, 2.6 * len(trajectories)), sharex=True)
    if len(trajectories) == 1:
        axes = [axes]

    for ax, (label, traj) in zip(axes, trajectories.items()):
        x = traj[:, 0]
        k = np.arange(len(x))
        ax.plot(k, x, marker='o', markersize=3, linewidth=1.1, label=label)
        ax.set_ylabel(ylabel)
        ax.set_ylim(-0.05, 1.05)
        ax.grid(True, alpha=0.3)
        ax.legend(loc='upper right')

    axes[-1].set_xlabel('Iteration step $k$')
    fig.suptitle(title, y=0.995)
    fig.tight_layout()
    fig.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.close(fig)

def plot_1d_delay_embedding(
    trajectories: Dict[str, np.ndarray], 
    tau: int,
    title: str,
    save_path: str, 
) -> None:
    fig, axes = plt.subplots(1, len(trajectories), figsize=(4.2 * len(trajectories), 4))
    if len(trajectories) == 1:
        axes = [axes]

    for ax, (label, traj) in zip(axes, trajectories.items()):
        x = traj[:, 0]
        ax.scatter(x[:-tau], x[tau:], s=10, alpha=0.75)
        ax.set_title(label)
        ax.set_xlabel(r'$x_k$')
        ax.set_ylabel(rf'$x_{{k+{tau}}}$')
        ax.set_xlim(-0.05, 1.05)
        ax.set_ylim(-0.05, 1.05)
        ax.set_aspect('equal', adjustable='box')
        ax.grid(True, alpha=0.3)

    fig.suptitle(title, y=1.02)
    fig.tight_layout()
    fig.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.close(fig)

def plot_henon_time_series(
    trajectories: Dict[str, np.ndarray],
    title: str,
    save_path: str,
) -> None:
    fig, axes = plt.subplots(len(trajectories), 1, figsize=(8, 2.6 * len(trajectories)), sharex=True)
    if len(trajectories) == 1:
        axes = [axes]

    for ax, (label, traj) in zip(axes, trajectories.items()):
        x = traj[:, 0]
        k = np.arange(len(x))
        ax.plot(k, x, marker='o', markersize=2.5, linewidth=1, label=label)
        ax.set_ylabel(r'State $x_k$')
        ax.grid(True, alpha=0.3)
        ax.legend(loc='upper right')

    axes[-1].set_xlabel('Iteration step $k$')
    fig.suptitle(title, y=0.995)
    fig.tight_layout()
    fig.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.close(fig)

def plot_henon_phase_portraits(
    trajectories: Dict[str, np.ndarray], 
    title: str,
    save_path: str,
) -> None:
    fig, axes = plt.subplots(1, len(trajectories), figsize=(4.2 * len(trajectories), 4))
    if len(trajectories) == 1:
        axes=[axes]

    for ax, (label, traj) in zip(axes, trajectories.items()):
        x, y = traj[:, 0], traj[:, 1]
        ax.scatter(x, y, s=4, alpha=0.7)
        ax.set_title(label)
        ax.set_xlabel(r'$x_k$')
        ax.set_ylabel(r'$y_k$')
        ax.grid(True, alpha=0.3)

    fig.suptitle(title, y=1.02)
    fig.tight_layout()
    fig.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.close(fig)
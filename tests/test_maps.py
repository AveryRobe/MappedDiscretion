import unittest
import numpy as np
from src.iterator import iterate_map
from src.maps import logistic_map, tent_map, henon_map

class TestDiscreteMaps(unittest.TestCase):
    def test_logistic_fixed_point(self):
        r = 2.5
        x_star = 1 - 1 / r
        traj = iterate_map(logistic_map, x0=x_star, n_steps=10, r=r)
        np.testing.assert_allclose(traj[:, 0], x_star, atol=1e-12)

    def test_logistic_known_steps(self):
        traj = iterate_map(logistic_map, x0=0.25, n_steps=2, r=2)
        expected = np.array([0.25, 0.375, 0.46875])
        np.testing.assert_allclose(traj[:, 0], expected, atol=1e-12)

    def test_tent_fixed_point(self):
        mu = 1.5
        x_star = mu / (mu + 1)
        traj = iterate_map(tent_map, x0=x_star, n_steps=10, mu=mu)
        np.testing.assert_allclose(traj[:, 0], x_star, atol=1e-12)

    def test_tent_known_steps(self):
        traj = iterate_map(tent_map, x0=0.4, n_steps=2, mu=1.8)
        expected = np.array([0.4, 0.72, 0.504])
        np.testing.assert_allclose(traj[:, 0], expected, atol=1e-12)

    def test_henon_fixed_point(self):
        a, b = 1.4, 0.3
        x_star = (-(1 - b) + np.sqrt((1 - b) ** 2 + 4 * a)) / (2 * a)
        y_star = b * x_star
        traj = iterate_map(henon_map, x0=[x_star, y_star], n_steps=10, a=a, b=b)
        np.testing.assert_allclose(traj[:, 0], x_star, atol=1e-12)
        np.testing.assert_allclose(traj[:, 1], y_star, atol=1e-12)

    def test_transient_discard(self):
        traj_full = iterate_map(logistic_map, x0=0.2, n_steps=15, transient=0, r=3.2)
        traj_trimmed = iterate_map(logistic_map, x0=0.2, n_steps=10, transient=5, r=3.2)
        np.testing.assert_allclose(traj_trimmed, traj_full[5:], atol=1e-12)

if __name__ == '__main__':
    unittest.main()
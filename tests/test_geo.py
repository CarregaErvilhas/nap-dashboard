"""Unit tests for scripts/geo.py."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'scripts'))
import geo  # noqa: E402

try:
    import numpy as np
    HAVE_NUMPY = True
except ImportError:
    HAVE_NUMPY = False


class TestGeo(unittest.TestCase):
    def test_zero_distance(self):
        self.assertEqual(geo.haversine_km(38.7223, -9.1393, 38.7223, -9.1393), 0.0)

    def test_lisbon_to_porto(self):
        # Lisbon (38.7223, -9.1393) to Porto (41.1579, -8.6291) is ~274 km
        d = geo.haversine_km(38.7223, -9.1393, 41.1579, -8.6291)
        self.assertAlmostEqual(d, 274.0, delta=2.0)

    def test_antipodal_clamped(self):
        # Must not raise ValueError from floating-point overshoot > 1.0 inside asin()
        d = geo.haversine_km(0.0, 0.0, 0.0, 180.0)
        self.assertAlmostEqual(d, 20015.09, delta=1.0)
        d2 = geo.haversine_km(38.7223, -9.1393, -38.7223, 170.8607)
        self.assertAlmostEqual(d2, 20015.09, delta=1.0)

    @unittest.skipUnless(HAVE_NUMPY, 'numpy not installed')
    def test_numpy_matches_scalar(self):
        lats = np.array([38.7223, 41.1579, -38.7223])
        lons = np.array([-9.1393, -8.6291, 170.8607])
        got = geo.haversine_km_np(38.7223, -9.1393, lats, lons)
        for i in range(len(lats)):
            self.assertAlmostEqual(
                float(got[i]),
                geo.haversine_km(38.7223, -9.1393, float(lats[i]), float(lons[i])),
                places=6,
            )


if __name__ == '__main__':
    unittest.main()

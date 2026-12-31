"""Independent quadrature and scan summaries. Optionally pass a Belle archive replay directory."""
import json
from pathlib import Path
import sys

import numpy as np
from numpy.testing import assert_allclose as close

root = Path(__file__).resolve().parents[1]
data = root / 'studies/01-belle-ii/data'
grid = np.load(root / 'phase-ii/B/inputs.npz')
edges = grid['E']
assert len(edges) == 101 and np.all(np.diff(edges) > 0)


def quadrature(order):
    # Gauss-Legendre nodes mapped separately into each physical truth bin.
    x, w = np.polynomial.legendre.leggauss(order)
    dt = np.diff(edges)[:, None] / 2
    t = edges[:-1, None] + dt * (1 + x)
    b, k = 5.279495, .495644
    r = np.sqrt(1 - t / (b + k)**2)
    z = (r - 1) / (r + 1)
    f = 1.304 * (.2545 + z * (-.71 + z * (.32 + .45 * z))) / (1 - t / 5.4158**2)
    p2 = ((b + k)**2 - t) * ((b - k)**2 - t) / (4 * b*b)
    c = (1.1663787e-5 * 1.468 * .04185 / (127.952 * .23124))**2
    sm = c * 1.638e-6 / (6.58211e-25 * 32 * np.pi**5) * p2**1.5 * f**2
    return t, dt * w, (sm * dt) @ w


t, measure, sm = quadrature(96)
close(sm, grid['S'], rtol=1e-8, atol=1e-14)
print('SM total, max absolute difference, order 48 vs 96', sm.sum(),
      abs(sm-grid['S']).max(), abs(sm-quadrature(48)[2]).max())


def weights(m, u, s, width):
    a = m * width
    area = (measure * a / ((t - m*m)**2 + a*a)).sum(axis=1)
    norm = np.pi - np.arctan(width/m)
    return np.r_[1., s + u * area / (sm * norm)]


for code, width, mode, expected in [
    ('01', .1, (2.10502958, 9.10229527, 1.00001361), (44.6446, 7.5163, 6.0626, 5.80, 2335.47)),
    ('05', .5, (2.22600063, 11.06925729, .99994954), (12.7718, 7.5541, 2.1850, 7.15, 207.82)),
]:
    scan = np.load(data / f'scan{width}.npz')
    for cap in ('base', 'wide'):
        peak = np.max(scan[cap], axis=1)
        terms = scan['ratio'] * (peak[1:] > peak[0])
        assert len(terms) == 3500 and np.all(np.isfinite(terms))
        print(width, cap, 'threshold, tail, SE, tail ESS', peak[0], terms.mean(),
              terms.std()/np.sqrt(terms.size), terms.sum()**2 / (terms @ terms))
    if len(sys.argv) > 1:
        folder = Path(sys.argv[1])
        point = json.loads((folder / f'MAP_sm{code}.json').read_bytes())
        exact = point['mass'][0], point['NPscale'][0], 1 + .05*point['SMscale_decorrelated[0]'][0]
        close(exact, mode, rtol=0, atol=5.1e-9)
        mode = exact
    w = weights(*mode, width)
    i = w.argmax()
    benchmark = max(weights(2, 1, 1, width))
    close([w[i], benchmark], [expected[0], expected[2]], atol=5e-5, rtol=0)
    print(width, mode, 'peak, edges, benchmark', w[i], edges[i-1:i+1], benchmark)
    if len(sys.argv) == 1:
        continue
    model = json.loads((folder/'repo/models/knunu_model_bkx.json').read_bytes())
    A = np.vstack(model['map'])
    close(model['bins'][0][0][1:], edges)
    assert np.all(A >= 0) and np.all(A.sum(1) > 0)
    ratio = (A*w).sum(1)/A.sum(1)
    close(ratio.max(), expected[1], atol=5e-5, rtol=0)
    print('folded', ratio.max())
    for j, name in enumerate(('low', 'high')):
        record = np.load(folder / (code + name + '.npz'))
        n, big, small, B = (record[k] for k in ('n', 'big', 'small', 'B'))
        assert np.all(n >= 0) and np.all(n == np.floor(n))
        assert min(big.min(), small.min()) >= -1e-12
        z = big + np.maximum(0, n-1)*small
        close(z/z.sum(1, keepdims=True), A/A.sum(1, keepdims=True), atol=1e-12)
        close(B, big**2 + np.maximum(0, n-1)*small**2, atol=1e-12)
        floor = z**2/np.maximum(n, 1)
        if not j:
            counts, yields, budget = n, z, B.sum(1)
        np.testing.assert_array_equal(n, counts)
        close(z, yields, atol=1e-12)
        close(B.sum(1), budget, atol=1e-12)
        # Scalar greedy fill verifies both allocations conditional on archived counts and budgets.
        fit = floor.copy()
        for row, remaining in enumerate(budget - floor.sum(1)):
            for col in sorted(range(len(w)), key=w.__getitem__, reverse=bool(j)):
                add = min(max(0, remaining), .999*(z[row,col]**2-floor[row,col]))
                fit[row,col] += add
                remaining -= add
        close(fit, B, atol=1e-12)
        total = (fit*w**2).sum()
        close(total, expected[3+j], rtol=0, atol=.005)
        print(name, total)

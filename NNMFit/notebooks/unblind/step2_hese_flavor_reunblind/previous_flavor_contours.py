"""Flavor-triangle results of the previous HESE analyses, for comparison plots.

Taken from analysis/icrc_checks/Flavor_Ratio_scans.ipynb (HESE7and12_nonextendedonly.pdf).

Coordinates: the Ternary.flavor_triangle axes (`tax.ca`) have x = f_tau and y = f_e. All contours below are given as
lists of line segments (x, y) = (f_tau, f_e), ready for `tax.ca.plot(x, y)`.

HESE-7.5: the contour points of the HESE-7.5 publication as hard-coded in the ICRC notebook (cells 30/31), copied
verbatim. Note that the notebook names them fe_/fmu_/ftau_ but plots `tax.ca.plot(fe_list, fmu_list)`, i.e. the list
called "fe" is drawn as f_tau and the list called "fmu" as f_e (as are the best-fit stars). The segments here follow that
plotting, so they reproduce the published plot.
  - "nonextended": fe_HESE7_68 / fe_HESE7_95 (non-extended likelihood), best fit 0.29 : 0.43 : 0.28
  - "extended":    fe_HESE7_final_68 / fe_HESE7_final_95 (final result, extended likelihood), best fit 0.20 : 0.39 : 0.42

HESE-12: SAY data scan (HESE12_SCAN_DIR), contours extracted once with the method of the ICRC notebook
(get_contour_points: ScanHandler drop_unsuccessful=True, grided_TS_nutau_nue with N_grid=20, linear interpolation,
matplotlib contour at TS 2.37 / 5.99). Keeping all scan points (drop_unsuccessful=False, as NNMFit < v0.5 effectively did)
gives nearly the same contour; the dropped version matches the published figure and best fit best.
"""

# best fits as (f_e, f_mu, f_tau)
HESE75_BESTFIT = {
    "nonextended": (0.29, 0.43, 0.28),
    "extended":    (0.20, 0.39, 0.42),
}
HESE12_BESTFIT = (0.19258, 0.42576, 0.38165)

HESE12_SCAN_DIR = "/data/ana/Diffuse/GlobalFit_Flavor/FitResults/Data/HESE12/SPL/SAY/LvsE_largebins/kdefits/with_mgunprior/with_double_gradients/prioronholeice/"
HESE12_SETTINGS = {"llh": "SAY", "N_grid": 20, "drop_unsuccessful": True, "n_points": 86, "levels": {"68%": 2.37, "95%": 5.99}}

# ---------------------------------------------------------------------------
# HESE-7.5, verbatim from Flavor_Ratio_scans.ipynb (names as in the notebook, see the note above)
# ---------------------------------------------------------------------------
fe_HESE7_68 = [0.469, 0.427, 0.383, 0.307, 0.252, 0.197, 0.153, 0.107, 0.060, 0.024, 0.002, 0.003, 0.054, 0.194, 0.237, 0.298, 0.341, 0.399, 0.459, 0.498, 0.566, 0.613, 0.674, 0.726, 0.753, 0.784, 0.797]
fmu_HESE7_68 = [0.004, 0.022, 0.039, 0.075, 0.103, 0.137, 0.167, 0.200, 0.242, 0.275, 0.301, 0.701, 0.682, 0.603, 0.576, 0.531, 0.499, 0.455, 0.403, 0.368, 0.306, 0.259, 0.195, 0.135, 0.097, 0.044, 0.002]
ftau_HESE7_68 = [0.527, 0.551, 0.578, 0.618, 0.645, 0.666, 0.680, 0.693, 0.698, 0.701, 0.701, 0.297, 0.264, 0.203, 0.187, 0.171, 0.160, 0.147, 0.139, 0.133, 0.128, 0.128, 0.131, 0.139, 0.150, 0.172, 0.202]

fe_HESE7_95 = [0.169, 0.199, 0.241, 0.026, 0.000, 0.004, 0.029, 0.056, 0.084, 0.108, 0.129, 0.148]
fmu_HESE7_95 = [0.043, 0.027, 0.004, 0.138, 0.159, 0.948, 0.931, 0.912, 0.894, 0.875, 0.860, 0.846]
ftau_HESE7_95 = [0.788, 0.774, 0.755, 0.836, 0.841, 0.049, 0.041, 0.032, 0.022, 0.016, 0.011, 0.006]

fe_HESE7_final_68 = [0.438, 0.398, 0.346, 0.270, 0.199, 0.157, 0.119, 0.100, 0.084, 0.085, 0.101, 0.137, 0.173, 0.216, 0.258, 0.318, 0.396, 0.452, 0.519, 0.581, 0.633, 0.691, 0.823, 0.867]
fmu_HESE7_final_68 = [0.000, 0.021, 0.049, 0.098, 0.157, 0.199, 0.258, 0.296, 0.363, 0.411, 0.459, 0.504, 0.517, 0.514, 0.504, 0.481, 0.438, 0.401, 0.356, 0.307, 0.261, 0.207, 0.065, 0.002]
ftau_HESE7_final_68 = [0.562, 0.581, 0.605, 0.631, 0.645, 0.645, 0.623, 0.604, 0.553, 0.504, 0.440, 0.359, 0.310, 0.270, 0.238, 0.200, 0.165, 0.147, 0.125, 0.112, 0.107, 0.102, 0.113, 0.132]

fe_HESE7_final_95 = [0.255, 0.155, 0.108, 0.069, 0.038, 0.018, 0.008, 0.005, 0.002, 0.002, 0.003, 0.007, 0.009, 0.017, 0.034, 0.061, 0.113, 0.279, 0.327]
fmu_HESE7_final_95 = [0.003, 0.071, 0.113, 0.157, 0.210, 0.260, 0.301, 0.354, 0.388, 0.448, 0.496, 0.542, 0.586, 0.635, 0.680, 0.721, 0.746, 0.693, 0.667]
ftau_HESE7_final_95 = [0.742, 0.774, 0.779, 0.774, 0.752, 0.722, 0.690, 0.642, 0.609, 0.550, 0.501, 0.450, 0.404, 0.348, 0.286, 0.218, 0.140, 0.028, 0.006]

# contour pieces as drawn in the ICRC notebook: the non-extended contours are open curves broken at the triangle edges
_HESE75_LISTS = {
    ("nonextended", "68%"): (fe_HESE7_68, fmu_HESE7_68, [11]),
    ("nonextended", "95%"): (fe_HESE7_95, fmu_HESE7_95, [5]),
    ("extended", "68%"):    (fe_HESE7_final_68, fmu_HESE7_final_68, []),
    ("extended", "95%"):    (fe_HESE7_final_95, fmu_HESE7_final_95, []),
}


def hese75_segments(variant="nonextended", level="68%"):
    """HESE-7.5 contour as a list of (x, y) = (f_tau, f_e) segments for tax.ca.plot."""
    x_list, y_list, splits = _HESE75_LISTS[(variant, level)]
    edges = [0, *splits, len(x_list)]
    return [(x_list[a:b], y_list[a:b]) for a, b in zip(edges[:-1], edges[1:])]


# ---------------------------------------------------------------------------
# HESE-12 (SAY), extracted from HESE12_SCAN_DIR
# ---------------------------------------------------------------------------
HESE12_SEGMENTS = {
    "68%": [
        (
            [0.47363, 0.46895, 0.41684, 0.38450, 0.36474, 0.31263, 0.28738, 0.26053, 0.20842, 0.19741, 0.15632, 0.11373, 0.10421, 0.05211, 0.03969, 0.00000],
            [0.00000, 0.00192, 0.02925, 0.04511, 0.05428, 0.08210, 0.09023, 0.10146, 0.13068, 0.13534, 0.15276, 0.18045, 0.18800, 0.21945, 0.22556, 0.24955],
        ),
        (
            [0.00000, 0.05211, 0.06551, 0.10421, 0.14091, 0.15632, 0.20842, 0.23943, 0.26053, 0.29826, 0.31263, 0.36474, 0.38860, 0.41684, 0.46890, 0.46895, 0.52105, 0.52318, 0.57316, 0.58129, 0.62526, 0.64365, 0.67737, 0.69809, 0.72947, 0.74489, 0.78158, 0.78995, 0.82347, 0.83368, 0.85575],
            [0.62099, 0.59512, 0.58647, 0.56520, 0.54135, 0.53213, 0.51032, 0.49624, 0.48303, 0.45113, 0.44020, 0.41860, 0.40602, 0.39001, 0.36090, 0.36088, 0.31742, 0.31579, 0.27624, 0.27068, 0.23895, 0.22556, 0.20085, 0.18045, 0.15079, 0.13534, 0.09887, 0.09023, 0.04511, 0.02913, 0.00000],
        ),
    ],
    "95%": [
        (
            [0.24095, 0.20842, 0.15632, 0.14079, 0.10421, 0.05211, 0.03976, 0.00000],
            [0.00000, 0.01465, 0.03808, 0.04511, 0.06274, 0.08506, 0.09023, 0.10688],
        ),
        (
            [0.07204, 0.10421, 0.13918, 0.15632, 0.18504, 0.20842, 0.23934, 0.26053, 0.31263],
            [0.81203, 0.79041, 0.76692, 0.75636, 0.72180, 0.70577, 0.67669, 0.66082, 0.64254],
        ),
    ],
}


def hese12_segments(level="68%"):
    """HESE-12 (SAY) contour as a list of (x, y) = (f_tau, f_e) segments for tax.ca.plot."""
    return [(list(x), list(y)) for x, y in HESE12_SEGMENTS[level]]


def bestfit_xy(fractions):
    """(f_e, f_mu, f_tau) -> plotting position (x, y) = (f_tau, f_e) on the flavor triangle."""
    f_e, f_mu, f_tau = fractions
    return f_tau, f_e

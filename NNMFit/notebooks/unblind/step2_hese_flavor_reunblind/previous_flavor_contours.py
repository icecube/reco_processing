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

Inelasticity (5 yr): the flavor result of the 5-year inelasticity study, traced from the published figure (see the
section at the end), best fit 0 : 0.21 : 0.79.
MESE: TS grids of the MESE flavor analysis (flavor_triangle/mese_contour.json for the BPL, the normal data result, and
flavor_triangle/mese_contour_spl.json for the SPL), contours drawn as in the MESE notebook Plot_Flavor_Contours.ipynb
(tax.ca.contour(ftau, fe, TS) at TS 2.3 / 5.99, grid TS as stored).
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


# ---------------------------------------------------------------------------
# Inelasticity study, 5 years (best fit 0 : 0.21 : 0.79), traced from the published figure.
# Each level is a band between an "upper" and a "lower" open curve, both running from one triangle edge to another.
# origin: "traced" or "bridged_over_label" (interpolated where a label in the figure covers the line). A few points are
# slightly negative (>= -0.008, tracing precision) and kept as traced.
# ---------------------------------------------------------------------------
INELASTICITY5_BESTFIT = (0.0, 0.21, 0.79)

_INELASTICITY5_CSV = """contour,f_e,f_mu,f_tau,origin
upper_95,-0.003,0.475,0.528,traced
upper_95,0.002,0.475,0.523,traced
upper_95,0.008,0.475,0.517,traced
upper_95,0.012,0.478,0.51,traced
upper_95,0.016,0.482,0.502,traced
upper_95,0.022,0.482,0.497,traced
upper_95,0.026,0.485,0.49,traced
upper_95,0.031,0.485,0.484,traced
upper_95,0.035,0.488,0.477,traced
upper_95,0.041,0.488,0.471,traced
upper_95,0.045,0.491,0.464,traced
upper_95,0.049,0.495,0.456,traced
upper_95,0.055,0.495,0.451,traced
upper_95,0.059,0.498,0.443,traced
upper_95,0.063,0.501,0.436,traced
upper_95,0.069,0.501,0.43,traced
upper_95,0.073,0.504,0.423,traced
upper_95,0.078,0.504,0.417,traced
upper_95,0.082,0.508,0.41,traced
upper_95,0.086,0.511,0.403,traced
upper_95,0.092,0.511,0.397,traced
upper_95,0.096,0.514,0.39,traced
upper_95,0.102,0.514,0.384,traced
upper_95,0.106,0.518,0.377,traced
upper_95,0.11,0.521,0.369,traced
upper_95,0.115,0.521,0.364,traced
upper_95,0.12,0.524,0.356,traced
upper_95,0.125,0.524,0.351,traced
upper_95,0.129,0.527,0.343,traced
upper_95,0.135,0.527,0.338,traced
upper_95,0.139,0.531,0.33,traced
upper_95,0.143,0.534,0.323,traced
upper_95,0.149,0.534,0.317,traced
upper_95,0.153,0.537,0.31,traced
upper_95,0.158,0.537,0.304,traced
upper_95,0.162,0.54,0.297,traced
upper_95,0.166,0.544,0.29,traced
upper_95,0.172,0.544,0.284,traced
upper_95,0.176,0.547,0.277,traced
upper_95,0.182,0.547,0.271,traced
upper_95,0.186,0.55,0.264,traced
upper_95,0.19,0.554,0.257,traced
upper_95,0.196,0.554,0.251,traced
upper_95,0.2,0.557,0.244,traced
upper_95,0.205,0.557,0.238,traced
upper_95,0.209,0.56,0.231,bridged_over_label
upper_95,0.214,0.562,0.224,bridged_over_label
upper_95,0.219,0.564,0.217,bridged_over_label
upper_95,0.224,0.566,0.211,bridged_over_label
upper_95,0.228,0.567,0.204,bridged_over_label
upper_95,0.233,0.569,0.198,bridged_over_label
upper_95,0.238,0.571,0.191,bridged_over_label
upper_95,0.243,0.573,0.184,bridged_over_label
upper_95,0.247,0.575,0.178,bridged_over_label
upper_95,0.252,0.577,0.171,bridged_over_label
upper_95,0.257,0.579,0.165,bridged_over_label
upper_95,0.261,0.581,0.158,bridged_over_label
upper_95,0.266,0.582,0.151,bridged_over_label
upper_95,0.271,0.584,0.145,bridged_over_label
upper_95,0.276,0.586,0.138,bridged_over_label
upper_95,0.28,0.588,0.131,bridged_over_label
upper_95,0.285,0.59,0.125,bridged_over_label
upper_95,0.29,0.592,0.118,bridged_over_label
upper_95,0.295,0.593,0.112,traced
upper_95,0.299,0.596,0.105,traced
upper_95,0.305,0.596,0.099,traced
upper_95,0.309,0.599,0.092,traced
upper_95,0.313,0.603,0.084,traced
upper_95,0.318,0.603,0.079,traced
upper_95,0.323,0.606,0.071,traced
upper_95,0.328,0.606,0.066,traced
upper_95,0.332,0.609,0.058,traced
upper_95,0.338,0.609,0.053,traced
upper_95,0.342,0.613,0.045,traced
upper_95,0.346,0.616,0.038,traced
upper_95,0.352,0.616,0.033,traced
upper_95,0.356,0.619,0.025,traced
upper_95,0.361,0.619,0.02,traced
upper_95,0.365,0.622,0.012,traced
upper_95,0.371,0.622,0.007,traced
upper_95,0.375,0.626,-0.001,traced
upper_95,0.379,0.629,-0.008,traced
upper_68,-0.001,0.373,0.627,traced
upper_68,0.005,0.373,0.622,traced
upper_68,0.009,0.377,0.614,traced
upper_68,0.014,0.377,0.609,traced
upper_68,0.019,0.38,0.601,traced
upper_68,0.024,0.38,0.596,traced
upper_68,0.028,0.383,0.589,traced
upper_68,0.034,0.383,0.583,traced
upper_68,0.038,0.387,0.576,traced
upper_68,0.044,0.387,0.57,traced
upper_68,0.048,0.39,0.563,traced
upper_68,0.053,0.391,0.556,bridged_over_label
upper_68,0.057,0.393,0.55,bridged_over_label
upper_68,0.062,0.394,0.543,bridged_over_label
upper_68,0.067,0.396,0.537,bridged_over_label
upper_68,0.072,0.398,0.53,bridged_over_label
upper_68,0.077,0.399,0.524,bridged_over_label
upper_68,0.082,0.401,0.517,bridged_over_label
upper_68,0.087,0.403,0.511,bridged_over_label
upper_68,0.092,0.404,0.504,bridged_over_label
upper_68,0.096,0.406,0.498,bridged_over_label
upper_68,0.101,0.407,0.491,bridged_over_label
upper_68,0.106,0.409,0.485,bridged_over_label
upper_68,0.111,0.411,0.478,bridged_over_label
upper_68,0.116,0.412,0.472,bridged_over_label
upper_68,0.121,0.414,0.465,bridged_over_label
upper_68,0.126,0.415,0.459,bridged_over_label
upper_68,0.131,0.417,0.453,bridged_over_label
upper_68,0.135,0.418,0.446,bridged_over_label
upper_68,0.139,0.423,0.438,traced
upper_68,0.145,0.423,0.433,traced
upper_68,0.15,0.423,0.427,traced
upper_68,0.154,0.426,0.42,traced
upper_68,0.16,0.426,0.414,traced
upper_68,0.166,0.426,0.408,traced
upper_68,0.17,0.429,0.401,traced
upper_68,0.174,0.432,0.394,traced
upper_68,0.18,0.432,0.388,traced
upper_68,0.185,0.432,0.382,traced
upper_68,0.189,0.436,0.375,traced
upper_68,0.195,0.436,0.369,traced
upper_68,0.199,0.439,0.362,traced
upper_68,0.205,0.439,0.356,traced
upper_68,0.209,0.442,0.349,traced
upper_68,0.214,0.442,0.343,traced
upper_68,0.218,0.446,0.336,traced
upper_68,0.224,0.446,0.33,traced
upper_68,0.23,0.446,0.325,traced
upper_68,0.234,0.449,0.317,traced
upper_68,0.239,0.449,0.312,traced
upper_68,0.243,0.452,0.304,traced
upper_68,0.249,0.452,0.299,traced
upper_68,0.253,0.455,0.291,traced
upper_68,0.259,0.455,0.286,traced
upper_68,0.263,0.459,0.278,traced
upper_68,0.269,0.459,0.273,traced
upper_68,0.273,0.462,0.266,traced
upper_68,0.278,0.462,0.26,traced
upper_68,0.284,0.462,0.254,traced
upper_68,0.288,0.465,0.247,traced
upper_68,0.294,0.465,0.241,traced
upper_68,0.298,0.468,0.234,traced
upper_68,0.303,0.468,0.228,traced
upper_68,0.307,0.472,0.221,traced
upper_68,0.313,0.472,0.215,traced
upper_68,0.319,0.472,0.21,traced
upper_68,0.323,0.475,0.202,traced
upper_68,0.328,0.475,0.197,traced
upper_68,0.334,0.475,0.191,traced
upper_68,0.338,0.478,0.184,traced
upper_68,0.344,0.478,0.178,traced
upper_68,0.348,0.482,0.171,traced
upper_68,0.354,0.482,0.165,traced
upper_68,0.359,0.482,0.159,traced
upper_68,0.363,0.485,0.152,traced
upper_68,0.369,0.485,0.146,traced
upper_68,0.373,0.488,0.139,traced
upper_68,0.379,0.488,0.133,traced
upper_68,0.383,0.491,0.126,traced
upper_68,0.388,0.491,0.12,traced
upper_68,0.394,0.491,0.115,traced
upper_68,0.398,0.495,0.107,traced
upper_68,0.404,0.495,0.102,traced
upper_68,0.408,0.498,0.094,traced
upper_68,0.413,0.498,0.089,traced
upper_68,0.419,0.498,0.083,traced
upper_68,0.423,0.501,0.076,traced
upper_68,0.429,0.501,0.07,traced
upper_68,0.435,0.501,0.064,traced
upper_68,0.439,0.504,0.057,traced
upper_68,0.444,0.504,0.051,traced
upper_68,0.45,0.504,0.046,traced
upper_68,0.454,0.508,0.038,traced
upper_68,0.46,0.508,0.033,traced
upper_68,0.465,0.508,0.027,traced
upper_68,0.469,0.511,0.02,traced
upper_68,0.475,0.511,0.014,traced
upper_68,0.481,0.511,0.008,traced
upper_68,0.485,0.514,0.001,traced
upper_68,0.489,0.518,-0.006,traced
lower_68,-0.003,0.049,0.954,traced
lower_68,0.002,0.049,0.948,traced
lower_68,0.008,0.049,0.943,traced
lower_68,0.014,0.049,0.937,traced
lower_68,0.018,0.052,0.93,traced
lower_68,0.023,0.052,0.924,traced
lower_68,0.027,0.056,0.917,traced
lower_68,0.033,0.056,0.911,traced
lower_68,0.038,0.057,0.905,bridged_over_label
lower_68,0.043,0.058,0.899,bridged_over_label
lower_68,0.048,0.06,0.892,bridged_over_label
lower_68,0.053,0.061,0.886,bridged_over_label
lower_68,0.058,0.062,0.88,bridged_over_label
lower_68,0.063,0.063,0.873,bridged_over_label
lower_68,0.068,0.065,0.867,bridged_over_label
lower_68,0.073,0.066,0.861,bridged_over_label
lower_68,0.078,0.067,0.854,bridged_over_label
lower_68,0.083,0.069,0.848,bridged_over_label
lower_68,0.088,0.07,0.842,bridged_over_label
lower_68,0.093,0.071,0.835,bridged_over_label
lower_68,0.098,0.073,0.829,bridged_over_label
lower_68,0.103,0.074,0.823,bridged_over_label
lower_68,0.108,0.075,0.816,bridged_over_label
lower_68,0.113,0.077,0.81,bridged_over_label
lower_68,0.118,0.078,0.804,bridged_over_label
lower_68,0.123,0.079,0.797,bridged_over_label
lower_68,0.128,0.081,0.791,bridged_over_label
lower_68,0.134,0.082,0.785,traced
lower_68,0.139,0.082,0.779,traced
lower_68,0.143,0.085,0.772,traced
lower_68,0.149,0.085,0.766,traced
lower_68,0.153,0.088,0.759,traced
lower_68,0.159,0.088,0.753,traced
lower_68,0.164,0.088,0.747,traced
lower_68,0.168,0.092,0.74,traced
lower_68,0.174,0.092,0.734,traced
lower_68,0.178,0.095,0.727,traced
lower_68,0.184,0.095,0.721,traced
lower_68,0.188,0.098,0.714,traced
lower_68,0.193,0.098,0.708,traced
lower_68,0.197,0.102,0.701,traced
lower_68,0.203,0.102,0.695,traced
lower_68,0.209,0.102,0.69,traced
lower_68,0.213,0.105,0.682,traced
lower_68,0.219,0.105,0.677,traced
lower_68,0.223,0.108,0.669,traced
lower_68,0.228,0.108,0.664,traced
lower_68,0.232,0.111,0.656,traced
lower_68,0.238,0.111,0.651,traced
lower_68,0.242,0.115,0.643,traced
lower_68,0.248,0.115,0.638,traced
lower_68,0.253,0.115,0.632,traced
lower_68,0.257,0.118,0.625,traced
lower_68,0.263,0.118,0.619,traced
lower_68,0.267,0.121,0.612,traced
lower_68,0.273,0.121,0.606,traced
lower_68,0.277,0.124,0.599,traced
lower_68,0.282,0.124,0.593,traced
lower_68,0.286,0.128,0.586,traced
lower_68,0.292,0.128,0.58,traced
lower_68,0.296,0.131,0.573,traced
lower_68,0.302,0.131,0.567,traced
lower_68,0.306,0.134,0.56,traced
lower_68,0.312,0.134,0.554,traced
lower_68,0.316,0.138,0.547,traced
lower_68,0.321,0.138,0.541,traced
lower_68,0.325,0.141,0.534,traced
lower_68,0.331,0.141,0.528,traced
lower_68,0.335,0.144,0.521,traced
lower_68,0.341,0.144,0.515,traced
lower_68,0.346,0.144,0.509,traced
lower_68,0.35,0.147,0.502,traced
lower_68,0.356,0.147,0.497,traced
lower_68,0.36,0.151,0.489,traced
lower_68,0.366,0.151,0.484,traced
lower_68,0.37,0.154,0.476,traced
lower_68,0.376,0.154,0.471,traced
lower_68,0.38,0.157,0.463,traced
lower_68,0.385,0.157,0.458,traced
lower_68,0.389,0.161,0.45,traced
lower_68,0.393,0.164,0.443,traced
lower_68,0.399,0.164,0.437,traced
lower_68,0.403,0.167,0.43,traced
lower_68,0.409,0.167,0.424,traced
lower_68,0.413,0.17,0.417,traced
lower_68,0.418,0.17,0.411,traced
lower_68,0.422,0.174,0.404,traced
lower_68,0.428,0.174,0.398,traced
lower_68,0.432,0.177,0.391,traced
lower_68,0.438,0.177,0.385,traced
lower_68,0.442,0.18,0.378,traced
lower_68,0.448,0.18,0.372,traced
lower_68,0.452,0.183,0.365,traced
lower_68,0.457,0.183,0.359,traced
lower_68,0.461,0.187,0.352,traced
lower_68,0.467,0.187,0.346,traced
lower_68,0.471,0.19,0.339,traced
lower_68,0.475,0.193,0.332,traced
lower_68,0.481,0.193,0.326,traced
lower_68,0.485,0.197,0.319,traced
lower_68,0.49,0.197,0.313,traced
lower_68,0.494,0.2,0.306,traced
lower_68,0.5,0.2,0.3,traced
lower_68,0.504,0.203,0.293,traced
lower_68,0.508,0.206,0.285,traced
lower_68,0.514,0.206,0.28,traced
lower_68,0.518,0.21,0.272,traced
lower_68,0.524,0.21,0.267,traced
lower_68,0.528,0.213,0.259,traced
lower_68,0.533,0.213,0.254,traced
lower_68,0.537,0.216,0.247,traced
lower_68,0.541,0.219,0.239,traced
lower_68,0.547,0.219,0.234,traced
lower_68,0.551,0.222,0.226,bridged_over_label
lower_68,0.555,0.226,0.219,traced
lower_68,0.559,0.229,0.212,traced
lower_68,0.565,0.229,0.206,traced
lower_68,0.57,0.229,0.2,traced
lower_68,0.575,0.232,0.193,bridged_over_label
lower_68,0.58,0.233,0.187,traced
lower_68,0.584,0.236,0.18,traced
lower_68,0.588,0.239,0.173,traced
lower_68,0.594,0.239,0.167,traced
lower_68,0.598,0.242,0.16,traced
lower_68,0.602,0.246,0.152,traced
lower_68,0.608,0.246,0.147,traced
lower_68,0.612,0.249,0.139,traced
lower_68,0.617,0.249,0.134,traced
lower_68,0.621,0.252,0.126,traced
lower_68,0.625,0.256,0.119,traced
lower_68,0.631,0.256,0.113,traced
lower_68,0.635,0.259,0.106,traced
lower_68,0.639,0.262,0.099,traced
lower_68,0.645,0.262,0.093,traced
lower_68,0.649,0.265,0.086,traced
lower_68,0.653,0.269,0.078,traced
lower_68,0.659,0.269,0.073,traced
lower_68,0.663,0.272,0.065,traced
lower_68,0.667,0.275,0.058,traced
lower_68,0.671,0.278,0.051,traced
lower_68,0.676,0.278,0.045,traced
lower_68,0.68,0.282,0.038,traced
lower_68,0.684,0.285,0.031,traced
lower_68,0.69,0.285,0.025,traced
lower_68,0.694,0.288,0.018,traced
lower_68,0.698,0.292,0.01,traced
lower_68,0.704,0.292,0.005,traced
lower_68,0.71,0.292,-0.001,traced
lower_68,0.714,0.295,-0.008,traced
lower_95,0.176,0.003,0.821,traced
lower_95,0.181,0.003,0.815,traced
lower_95,0.187,0.003,0.81,traced
lower_95,0.193,0.003,0.804,traced
lower_95,0.198,0.003,0.798,traced
lower_95,0.202,0.007,0.791,traced
lower_95,0.208,0.007,0.785,traced
lower_95,0.214,0.007,0.78,traced
lower_95,0.219,0.007,0.774,traced
lower_95,0.223,0.01,0.767,traced
lower_95,0.229,0.01,0.761,traced
lower_95,0.235,0.01,0.755,traced
lower_95,0.24,0.01,0.75,traced
lower_95,0.245,0.013,0.742,traced
lower_95,0.25,0.013,0.737,traced
lower_95,0.256,0.013,0.731,traced
lower_95,0.262,0.013,0.725,traced
lower_95,0.266,0.016,0.718,traced
lower_95,0.271,0.016,0.712,traced
lower_95,0.277,0.016,0.707,traced
lower_95,0.281,0.02,0.699,traced
lower_95,0.287,0.02,0.694,traced
lower_95,0.292,0.02,0.688,traced
lower_95,0.298,0.02,0.682,traced
lower_95,0.302,0.023,0.675,traced
lower_95,0.308,0.023,0.669,traced
lower_95,0.313,0.023,0.664,traced
lower_95,0.317,0.026,0.656,traced
lower_95,0.323,0.026,0.651,bridged_over_label
lower_95,0.328,0.027,0.645,bridged_over_label
lower_95,0.334,0.028,0.639,bridged_over_label
lower_95,0.339,0.029,0.633,bridged_over_label
lower_95,0.344,0.03,0.626,bridged_over_label
lower_95,0.349,0.031,0.62,bridged_over_label
lower_95,0.354,0.032,0.614,bridged_over_label
lower_95,0.36,0.032,0.608,bridged_over_label
lower_95,0.365,0.033,0.602,bridged_over_label
lower_95,0.37,0.034,0.596,bridged_over_label
lower_95,0.375,0.035,0.589,bridged_over_label
lower_95,0.38,0.036,0.583,bridged_over_label
lower_95,0.386,0.037,0.577,bridged_over_label
lower_95,0.391,0.038,0.571,bridged_over_label
lower_95,0.396,0.039,0.565,bridged_over_label
lower_95,0.401,0.04,0.559,bridged_over_label
lower_95,0.406,0.041,0.552,bridged_over_label
lower_95,0.411,0.042,0.546,bridged_over_label
lower_95,0.415,0.046,0.539,traced
lower_95,0.421,0.046,0.533,traced
lower_95,0.427,0.046,0.527,traced
lower_95,0.432,0.046,0.522,traced
lower_95,0.436,0.049,0.514,traced
lower_95,0.442,0.049,0.509,traced
lower_95,0.448,0.049,0.503,traced
lower_95,0.452,0.052,0.496,traced
lower_95,0.457,0.052,0.49,traced
lower_95,0.463,0.052,0.484,traced
lower_95,0.469,0.052,0.479,traced
lower_95,0.473,0.056,0.471,traced
lower_95,0.479,0.056,0.466,traced
lower_95,0.484,0.056,0.46,traced
lower_95,0.488,0.059,0.453,traced
lower_95,0.494,0.059,0.447,traced
lower_95,0.5,0.059,0.441,traced
lower_95,0.504,0.062,0.434,traced
lower_95,0.509,0.062,0.428,traced
lower_95,0.515,0.062,0.423,traced
lower_95,0.519,0.066,0.415,traced
lower_95,0.525,0.066,0.41,traced
lower_95,0.53,0.066,0.404,traced
lower_95,0.534,0.069,0.397,traced
lower_95,0.54,0.069,0.391,traced
lower_95,0.546,0.069,0.385,traced
lower_95,0.55,0.072,0.378,traced
lower_95,0.555,0.072,0.372,traced
lower_95,0.561,0.072,0.367,traced
lower_95,0.565,0.075,0.359,traced
lower_95,0.571,0.075,0.354,traced
lower_95,0.577,0.075,0.348,traced
lower_95,0.581,0.079,0.341,traced
lower_95,0.586,0.079,0.335,traced
lower_95,0.592,0.079,0.329,traced
lower_95,0.596,0.082,0.322,traced
lower_95,0.602,0.082,0.316,traced
lower_95,0.606,0.085,0.309,traced
lower_95,0.611,0.085,0.304,traced
lower_95,0.617,0.085,0.298,traced
lower_95,0.621,0.088,0.291,traced
lower_95,0.627,0.088,0.285,traced
lower_95,0.632,0.088,0.279,traced
lower_95,0.636,0.092,0.272,traced
lower_95,0.642,0.092,0.266,traced
lower_95,0.648,0.092,0.261,traced
lower_95,0.652,0.095,0.253,traced
lower_95,0.657,0.095,0.248,traced
lower_95,0.663,0.095,0.242,traced
lower_95,0.667,0.098,0.235,traced
lower_95,0.673,0.098,0.229,traced
lower_95,0.677,0.102,0.222,traced
lower_95,0.683,0.102,0.216,traced
lower_95,0.688,0.102,0.21,traced
lower_95,0.692,0.105,0.203,traced
lower_95,0.698,0.105,0.197,traced
lower_95,0.704,0.105,0.192,traced
lower_95,0.708,0.108,0.184,traced
lower_95,0.713,0.108,0.179,traced
lower_95,0.719,0.108,0.173,traced
lower_95,0.723,0.111,0.166,traced
lower_95,0.729,0.111,0.16,traced
lower_95,0.733,0.115,0.153,traced
lower_95,0.738,0.115,0.147,traced
lower_95,0.744,0.115,0.141,traced
lower_95,0.748,0.118,0.134,traced
lower_95,0.754,0.118,0.128,traced
lower_95,0.758,0.121,0.121,traced
lower_95,0.764,0.121,0.115,traced
lower_95,0.769,0.121,0.11,traced
lower_95,0.773,0.124,0.102,traced
lower_95,0.779,0.124,0.097,traced
lower_95,0.785,0.124,0.091,traced
lower_95,0.789,0.128,0.084,traced
lower_95,0.794,0.128,0.078,traced
lower_95,0.798,0.131,0.071,traced
lower_95,0.804,0.131,0.065,traced
lower_95,0.808,0.134,0.058,traced
lower_95,0.814,0.134,0.052,traced
lower_95,0.819,0.134,0.046,traced
lower_95,0.823,0.138,0.039,traced
lower_95,0.829,0.138,0.033,traced
lower_95,0.833,0.141,0.026,traced
lower_95,0.839,0.141,0.02,traced
lower_95,0.844,0.141,0.015,traced
lower_95,0.849,0.144,0.007,traced
lower_95,0.854,0.144,0.002,traced
lower_95,0.86,0.144,-0.004,traced
"""

# contour name -> list of (f_e, f_mu, f_tau, origin)
INELASTICITY5_CONTOURS = {}
for _line in _INELASTICITY5_CSV.strip().splitlines()[1:]:
    _name, _fe, _fmu, _ftau, _origin = _line.split(",")
    INELASTICITY5_CONTOURS.setdefault(_name, []).append((float(_fe), float(_fmu), float(_ftau), _origin))


def inelasticity5_segments(level="68%"):
    """Inelasticity (5 yr) contour as a list of (x, y) = (f_tau, f_e) segments for tax.ca.plot: upper and lower curve."""
    tag = level.rstrip("%")
    return [([p[2] for p in INELASTICITY5_CONTOURS[f"{side}_{tag}"]], [p[0] for p in INELASTICITY5_CONTOURS[f"{side}_{tag}"]])
            for side in ("upper", "lower")]


# ---------------------------------------------------------------------------
# MESE, TS grids on (f_tau, f_e): {"ftau": [nx], "fe": [ny], "TS": [ny][nx]}
# ---------------------------------------------------------------------------
import json as _json
import os as _os

_MESE_DIR = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "flavor_triangle")
MESE_CONTOUR_FILES = {"BPL": _os.path.join(_MESE_DIR, "mese_contour.json"),
                      "SPL": _os.path.join(_MESE_DIR, "mese_contour_spl.json")}
MESE_BESTFIT = {"BPL": (0.29507855026775626, 0.376576404036219, 0.32834504569602463),
                "SPL": (0.27607480081688485, 0.3638672313715177, 0.3600579678115975)}
MESE_LEVELS = {"68%": 2.3, "95%": 5.99}


def mese_segments(model="BPL", level="68%"):
    """MESE contour as a list of (x, y) = (f_tau, f_e) segments for tax.ca.plot, from the TS grid of `model`."""
    import contourpy
    import numpy as np
    with open(MESE_CONTOUR_FILES[model]) as f:
        grid = _json.load(f)
    gen = contourpy.contour_generator(np.asarray(grid["ftau"]), np.asarray(grid["fe"]), np.asarray(grid["TS"]),
                                      line_type="Separate")
    return [(list(line[:, 0]), list(line[:, 1])) for line in gen.lines(MESE_LEVELS[level])]

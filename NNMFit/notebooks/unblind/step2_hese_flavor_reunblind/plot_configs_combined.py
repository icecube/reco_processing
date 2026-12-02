"""Plot configuration for reco_space_bdt_plots_combined.ipynb — step2_hese_flavor_reunblind, combined HESE sample.

All plot keys use the format:
  name-{graph_name}_channel-combined_count-{bool}_data-{bool}[_flavor][_nosyst]
where the graph name ends in the binning (energy_zenith / bdt1_bdt2, see reco_space_graphs_combined.ipynb),
_flavor plots split the astro component into NuE/NuMu/NuTau and _nosyst plots show the histograms without the
Snowstorm gradient shift.

Import PLOTS and GROUP_* constants from this module.
"""
import json
import numpy as np

# draw the conv/prompt parts of the muons, can be overridden per plot via the "plot_muon_split" key
PLOT_MUON_SPLIT = True

_DET_CONFIG = "IC86_pass2_SnowStorm_FTP_HESE_Combined"

# binning name -> binning and dim_info (same axes as the tracks plots of plot_configs.py)
BINNING_SPECS = {
    "energy_zenith": {
        "binning": {
            "reco_energy": np.geomspace(10**4.778, 10**7.1, 24),
            "reco_zenith": np.linspace(-1, 1, 11),
        },
        "dim_info": {
            "reco_energy": {"log_x": True,  "log_y": True, "x_label": r"$E_{\mathrm{reco}}$ [GeV]",      "sum_axes": 1, "flip": False, "ylim": (1e-2, 5e2)},
            "reco_zenith": {"log_x": False, "log_y": True, "x_label": r"$\cos(\theta_{\mathrm{reco}})$", "sum_axes": 0, "flip": True,  "ylim": (1e-2, 5e2)},
        },
    },
    "bdt1_bdt2": {
        "binning": {
            "bdt_scores1": np.linspace(0, 1, 11),
            "bdt_scores2": np.linspace(0, 1, 11),
        },
        "dim_info": {
            "bdt_scores1": {"log_x": False, "log_y": True, "x_label": "BDT1 score", "sum_axes": 1, "flip": False, "ylim": (1e-2, 5e2)},
            "bdt_scores2": {"log_x": False, "log_y": True, "x_label": "BDT2 score", "sum_axes": 0, "flip": False, "ylim": (1e-2, 5e2)},
        },
    },
}

# best fit with the PassingHESE passing fractions, fixed priors, new muon template and the PassingHESE gradients
_SCAN = "nbestfit50_all_param_2sigma_1D_10steps_PassingHESE_fixedprior_newmuon_fixedgrad"
_ASIMOV = "asimov_hese_HESEBestfit_SPL_3flavor"

# one detector systematic at its lower range bound / nominal / upper range bound, all other parameters at the
# best fit (values as written by reco_space_graphs_combined.ipynb)
_DETSYST_FILE = ("/data/user/tvaneede/GlobalFit/reco_processing/NNMFit/configs/flavor_globalfit/analysis_configs/data/hese/"
                 f"step2_hese_flavor_reunblind/plotting/{_SCAN}/{_SCAN}_detsyst_values.json")
with open(_DETSYST_FILE) as _f:
    _detsyst = json.load(_f)
DETSYST_POINTS = {p: [values[0], _detsyst["nominal"][p], values[-1]] for p, values in _detsyst["values"].items()}
DETSYST_BESTFIT = _detsyst["bestfit"]


# best fit with only the flavor composition changed (1:1:1 and pure flavors, total_astro_norm of the best fit)
FLAVOR_SCENARIO_KEYS = ["111", "100", "010", "001"]


def graph_name(kind, binning, param=None, value=None):
    """Graph name of reco_space_graphs_combined.ipynb; kind: bestfit, 3flavor, asimov, detsyst or flavor
    (param: the composition key of FLAVOR_SCENARIO_KEYS)"""
    if kind == "bestfit":
        return f"{_SCAN}_combined_{binning}"
    if kind == "3flavor":
        return f"{_SCAN}_combined_{binning}_3flavor"
    if kind == "asimov":
        return f"{_ASIMOV}_combined_{binning}"
    if kind == "detsyst":
        return f"{_SCAN}_combined_{binning}_detsyst_{param}_{value:.4g}"
    if kind == "flavor":
        return f"{_SCAN}_combined_{binning}_flavor{param}"
    raise ValueError(kind)


# (graph name, binning, plot_flavor); the 3-flavor graphs (3flavor, asimov, detsyst, flavor) make both the component and
# the flavor plots
_SCANS = []
for _binning in BINNING_SPECS:
    _SCANS += [(graph_name("bestfit", _binning), _binning, False),
               (graph_name("3flavor", _binning), _binning, True)]
    _SCANS += [(graph_name("asimov", _binning), _binning, f) for f in (False, True)]
    _SCANS += [(graph_name("detsyst", _binning, p, v), _binning, f)
               for p, values in DETSYST_POINTS.items() for v in values for f in (False, True)]
    _SCANS += [(graph_name("flavor", _binning, k), _binning, f) for k in FLAVOR_SCENARIO_KEYS for f in (False, True)]

PLOTS = []
for _scan_name, _binning, _plot_flavor in _SCANS:
    _spec = BINNING_SPECS[_binning]
    for _show_count in [True, False]:
        for _plot_data in [True, False]:
            for _no_syst in [False, True]:
                PLOTS.append({
                    "key":             f"name-{_scan_name}_channel-combined_count-{_show_count}_data-{_plot_data}"
                                       f"{'_flavor' if _plot_flavor else ''}{'_nosyst' if _no_syst else ''}",
                    "det_config":      _DET_CONFIG,
                    "title":           "",
                    "scans":           [(_scan_name, "MC")],
                    "binning":         _spec["binning"],
                    "dim_info":        _spec["dim_info"],
                    "show_counts":     _show_count,
                    "plot_data":       _plot_data,
                    "plot_components": True,
                    "plot_flavor":     _plot_flavor,
                    "plot_muon":       True,
                    "plot_muon_split": PLOT_MUON_SPLIT,
                    "no_syst":         _no_syst,
                    "show_chi2":       False,
                    "show_ks":         False,
                })

# ---------------------------------------------------------------------------
# Convenience key groups
# ---------------------------------------------------------------------------

def _group(scan_names, suffix):
    return [f"name-{s}_channel-combined_count-{c}_data-{d}{suffix}"
            for s in scan_names for c in (True, False) for d in (True, False)]

_bestfit = [graph_name("bestfit", b) for b in BINNING_SPECS]
_3flavor = [graph_name("3flavor", b) for b in BINNING_SPECS]
_asimov  = [graph_name("asimov", b) for b in BINNING_SPECS]
_detsyst = [graph_name("detsyst", b, p, v) for b in BINNING_SPECS for p, values in DETSYST_POINTS.items() for v in values]

# best fit: component plots (fit parametrization) and flavor plots (3-flavor parametrization), with and without
# the Snowstorm gradient shift
GROUP_COMBINED = (_group(_bestfit, "") + _group(_bestfit, "_nosyst")
                  + _group(_3flavor, "_flavor") + _group(_3flavor, "_flavor_nosyst"))
# Asimov baseline: component and flavor plots
GROUP_COMBINED_ASIMOV = [k for suffix in ("", "_nosyst", "_flavor", "_flavor_nosyst") for k in _group(_asimov, suffix)]
# one detector systematic at a time (the nosyst plots are the same for every value: the detector systematics only
# enter the Snowstorm shift)
GROUP_COMBINED_DETSYST = [k for suffix in ("", "_flavor") for k in _group(_detsyst, suffix)]
# best fit with only the flavor composition changed: component and flavor plots
GROUP_COMBINED_FLAVOR = [k for suffix in ("", "_flavor")
                         for k in _group([graph_name("flavor", b, k) for b in BINNING_SPECS for k in FLAVOR_SCENARIO_KEYS], suffix)]
GROUP_ALL = GROUP_COMBINED + GROUP_COMBINED_ASIMOV

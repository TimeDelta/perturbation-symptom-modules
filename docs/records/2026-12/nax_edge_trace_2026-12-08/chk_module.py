"""Own recomputation of T2 module numbers at 4c764622 (run with PYTHONPATH=<chk_src>)."""
import math
from mechanistic_pathway_learning.graph import membrane_potential as m
RT = m.thermal_voltage_millivolts()
print("RT/F mV", RT)
for ion in ("Na+", "K+", "Cl-", "Ca2+"):
    print(ion, "E", m.nernst_potential_millivolts(ion), "E-Vrest", m.pore_driving_force_millivolts(ion))
print("g_total", m.total_resting_conductance_microsiemens_per_square_centimetre())
share_na = 20.0 / 110.0
c_na_c_by_hand = -share_na * RT / 1
print("c_Na,c by hand", c_na_c_by_hand, "module", m.driving_force_coefficients_millivolts()[("Na+", "c")])
I_na_by_hand = 20.0 * abs(m.nernst_potential_millivolts("Na+") - (-72.6)) * 1e-3
print("I_Na by hand", I_na_by_hand, "module", m.leak_current_microamperes_per_square_centimetre("Na+"))
w_by_hand = abs(c_na_c_by_hand * 0.0995) * I_na_by_hand
print("pool Na c weight by hand", w_by_hand, "sign", math.copysign(1, c_na_c_by_hand * 0.0995))
print("clamped_pool_edge_weights", m.clamped_pool_edge_weights())
na_only = m.conductance_edge_for_a_pore("Na+", None)
nalcn = m.conductance_edge_for_a_pore(None, "NALCN")
print("Na-only", na_only)
print("Na-only by hand", 20.0 * abs(m.nernst_potential_millivolts("Na+") + 72.6) / 110.0)
print("NALCN", nalcn)
for cls in ("Nav", "NMDA", "nicotinic, neuronal", "nicotinic, muscle", "AMPA", "kainate", "5-HT3", "P2X", "TRPM4/5", "HCN"):
    s, w, ev = m.conductance_edge_for_a_pore(None, cls)
    print(cls, s, w, m.mixed_pore_reversal_potential_millivolts(m.MIXED_PORE_PERMEABILITIES[cls]))
pool = m.clamped_pool_edge_weights()[("Na+", "c")][1]
print("ratio Na-only/pool", na_only[1] / pool, "NALCN/pool", nalcn[1] / pool)
print("SCN7A class", m.mixed_pore_class_of_gene("SCN7A"))

# Sawtooth-field and benchmark-geometry provenance

The five selected Phase B clean-cg cases are documented by the author-supplied grep output from Quantum ESPRESSO XML. Duplicate blg.xml and blg.save/data-file-schema.xml records match for each sawtoothEnergy element; they are copies, not independent simulations. qe_sawtooth_parameters.csv preserves the transcribed XML excerpts and field parameters. These verify the signed eamp, edir, emaxpos and eopreg values for all five cases.

Additional corresponding-author confirmation on 20 December 2026 reports direct inspection of the three benchmark XML files (ecut_ref_120_cg, F_m005_cg, F_p020_cg): identical geometry, input.electric_potential = sawtooth_potential, input.dipole_correction = true, and a3 = 44.12510501 bohr. The two carbon planes are at z = 18.89726125 and 25.22784376 bohr, two atoms per plane. These reported values are transcribed in benchmark_geometry_confirmation.json. The complete XML files were not supplied to the document auditor, so this is author-confirmed provenance rather than an independent raw XML replay.

The derived fractional atomic heights are 0.428265525 and 0.571734475. The reset interval is 0.85–0.95, or 19.8475–22.1825 Å in the 23.350 Å cell. The nearest-plane normal separation is 6.4975 Å, establishing that the interval is in the geometric vacuum between periodic graphene planes for these three cases. This does not quantify residual vacuum charge density or establish finite-field convergence.

The 25 Å zero-field vacuum-sensitivity calculation has an inferred reset interval of 21.25–23.75 Å; the explicit geometry and dipole flags were not separately confirmed for the two sensitivity cases. The owner confirmation does not replace full original input files for future independent replay. No calculations, original archive data, scores, or physical claims were modified.

QE input reference: https://www.quantum-espresso.org/Doc/INPUT_PW.html (edir, emaxpos, eopreg, eamp, dipfield).

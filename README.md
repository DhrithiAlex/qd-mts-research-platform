# Quantum-dot visualization prototype

Educational web visualization using illustrative quantum-dot material scores, disease-module presets and targeting examples. This is a computational interface demonstration, not experimental or clinical validation, a diagnostic system, a disease classifier, or a recommendation about which material, biomarker, or treatment to use. The underlying biomedical assertions and score inputs have not been independently clinically or experimentally verified; the original research notes are background hypotheses requiring specialist review. No patient data should be entered.

The ranking is a transparent weighted mean of stipulated 0–10 inputs, scaled to 0–100. With zero total weight it returns no ranking, and tied scores receive the same rank. It cannot establish diagnostic performance, biocompatibility or material suitability. The current HTML loads Chart.js and Three.js via CDN; offline operation is not guaranteed.

Open QD_Research_Platform.html in a browser. The numerical ranking tests can be run with `node --test tests/ranking.test.js`. Full browser/rendering and clinical/scientific review remain pending. Historical screenshots are illustrative and are superseded by the revised limitation labels.

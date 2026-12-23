# Quantum-dot visualization prototype

![Numerical result from the default laboratory configuration](assets/cover.png)

## Interactive numerical laboratory

**Synthetic design-score laboratory** — a local computational application with parameter controls, calculated metrics, numerical plots and JSON export. Results are derived from the documented model and are not experimental observations.

~~~bash
python -m pip install numpy
python lab.py
~~~

Open http://127.0.0.1:8000. Run the independent reference tests with `python -m unittest discover -s tests -p test_lab.py -v`. Read [the derivation, benchmarks and model limitations](docs/MATHEMATICS.md). The server binds to loopback only.

## Original project and validation record

Educational web visualization using illustrative quantum-dot material scores, disease-module presets and targeting examples. This is a computational interface demonstration, not experimental or clinical validation, a diagnostic system, a disease classifier, or a recommendation about which material, biomarker, or treatment to use. The underlying biomedical assertions and score inputs have not been independently clinically or experimentally verified; the original research notes are background hypotheses requiring specialist review. No patient data should be entered.

The ranking is a transparent weighted mean of stipulated 0–10 inputs, scaled to 0–100. With zero total weight it returns no ranking, and tied scores receive the same rank. It cannot establish diagnostic performance, biocompatibility or material suitability. The current HTML loads Chart.js and Three.js via CDN; offline operation is not guaranteed.

Open QD_Research_Platform.html in a browser. The numerical ranking tests can be run with `node --test tests/ranking.test.js`. Full browser/rendering and clinical/scientific review remain pending. Historical screenshots are illustrative and are superseded by the revised limitation labels.

# Building Space Adjacency Audit

Compare required room adjacencies with observed undirected links.

Created and owned by Shoukhin. MIT license.

Python 3.10+; standard library only. Offline reference CLI; supplied observations only, no live integration. Not a building code, structural safety or professional design certification.

Run: `python tool.py example.json`

Tests: `python -m unittest -v`

Input fields: required, observed. See example.json for synthetic input and cases.json for expected output. Use consistent units; envelope inputs are square metres, W/(m2 K), and kelvin.

#architecture #bim #python #opensource #unlimitedbdlabs #automation

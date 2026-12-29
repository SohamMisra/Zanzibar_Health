# Healthcare access in Zanzibar (Z5007 project)

Run from this folder (Python 3.9+):

    python scripts/download_data.py                  # needs internet
    python -c "from src.graph import load_graph as l; g = l('data/roads.json'); print(len(g.coords), 'nodes')"
    python -m unittest discover -s tests             # fails until src/heap.py is written

Data: (c) OpenStreetMap contributors, Open Database License.

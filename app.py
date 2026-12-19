import os
from flask import Flask, send_from_directory, request, jsonify
from mp_api.client import MPRester

app = Flask(__name__)

# Common names mapped to formulas; other searches can be entered as formulas.
NAME_TO_FORMULA = {
    "silicon": "Si", "silica": "SiO2", "quartz": "SiO2",
    "titanium dioxide": "TiO2", "titania": "TiO2",
    "iron oxide": "Fe2O3", "hematite": "Fe2O3",
    "lithium iron phosphate": "LiFePO4", "lifepo4": "LiFePO4",
    "gallium arsenide": "GaAs", "gallium nitride": "GaN",
    "copper oxide": "CuO", "aluminum oxide": "Al2O3", "alumina": "Al2O3",
    "graphene": "C", "diamond": "C", "carbon": "C",
    "sodium chloride": "NaCl", "salt": "NaCl",
    "magnesium oxide": "MgO", "zinc oxide": "ZnO",
}

@app.get("/")
def home():
    return send_from_directory(app.root_path, "index.html")

@app.get("/api/search")
def search_material():
    raw = request.args.get("q", "").strip()
    if not raw:
        return jsonify(ok=False, error="Please enter a material name or chemical formula."), 400

    api_key = os.getenv("MP_API_KEY", "").strip()
    if not api_key:
        return jsonify(ok=False, needs_key=True,
                       error="Live database access is not connected yet. The site owner must add an MP_API_KEY in the hosting settings."), 503

    formula = NAME_TO_FORMULA.get(raw.casefold(), raw)
    fields = ["material_id", "formula_pretty", "band_gap", "density",
              "energy_above_hull", "is_stable", "symmetry", "volume"]
    try:
        with MPRester(api_key) as mpr:
            docs = mpr.materials.summary.search(
                formula=formula, fields=fields, num_chunks=1, chunk_size=10
            )
        results = []
        for doc in docs[:10]:
            sym = getattr(doc, "symmetry", None)
            results.append({
                "id": str(getattr(doc, "material_id", "")),
                "formula": getattr(doc, "formula_pretty", None),
                "band_gap": getattr(doc, "band_gap", None),
                "density": getattr(doc, "density", None),
                "energy_above_hull": getattr(doc, "energy_above_hull", None),
                "is_stable": getattr(doc, "is_stable", None),
                "crystal_system": getattr(sym, "crystal_system", None) if sym else None,
                "space_group": getattr(sym, "symbol", None) if sym else None,
                "volume": getattr(doc, "volume", None),
            })
        return jsonify(ok=True, query=raw, formula=formula,
                       count=len(results), results=results,
                       source="Materials Project")
    except Exception:
        return jsonify(ok=False,
                       error="The database search failed. Check the formula and API key, then try again."), 502

@app.get("/<path:filename>")
def assets(filename):
    return send_from_directory(app.root_path, filename)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)), debug=False)

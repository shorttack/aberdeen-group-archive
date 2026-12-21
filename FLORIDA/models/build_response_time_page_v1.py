#!/usr/local/bin/python3
"""Embed florida_response_time_model_v1.json into the HTML template -> self-contained page (v1)."""
import json, pathlib
here = pathlib.Path(__file__).parent
model = json.loads((here / "florida_response_time_model_v1.json").read_text())
tpl = (here / "FLORIDA-RESPONSE-TIME-MODEL_v1.template.html").read_text()
assert tpl.count("/*__MODEL_JSON__*/") == 1
out = tpl.replace("/*__MODEL_JSON__*/", json.dumps(model, ensure_ascii=False).replace("</", "<\\/"))
(here / "FLORIDA-RESPONSE-TIME-MODEL_v1.html").write_text(out)
print("wrote FLORIDA-RESPONSE-TIME-MODEL_v1.html", len(out), "bytes")

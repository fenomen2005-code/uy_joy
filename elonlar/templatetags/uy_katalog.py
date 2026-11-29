import json
from pathlib import Path
from django import template
from elonlar.models import Uy

register = template.Library()


@register.simple_tag
def katalog_natijalari(tuman, turi, xonalar, narx_min, narx_max, query=''):
    if any((turi, xonalar, narx_min, narx_max)):
        return []
    source = Path(__file__).resolve().parents[1] / "data" / "majmualar.json"
    projects = json.loads(source.read_text(encoding="utf-8"))
    for word in query[:150].casefold().split():
        projects = [p for p in projects if any(
            word in p[field].casefold() for field in ("name", "address", "district")
        )]
    if not tuman:
        return projects

    def normalize(value):
        return value.lower().removesuffix(" tumani").translate(str.maketrans("", "", "'‘’"))

    district = normalize(dict(Uy.TUMANLAR).get(tuman, ""))
    return [p for p in projects if normalize(p["district"]) == district]

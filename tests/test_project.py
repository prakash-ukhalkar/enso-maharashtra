"""Fast structural checks. They need no downloaded data, so they also run in CI."""
from pathlib import Path
import nbformat
import pytest
import yaml
from IPython.core.inputtransformer2 import TransformerManager

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = sorted((ROOT / "notebooks").glob("*.ipynb"))


def test_all_stages_present():
    assert [p.name[:2] for p in NOTEBOOKS] == [f"{i:02d}" for i in range(21)]


@pytest.mark.parametrize("path", NOTEBOOKS, ids=lambda p: p.stem)
def test_notebook_is_valid_and_compiles(path):
    nb = nbformat.read(path, as_version=4)
    nbformat.validate(nb)
    for cell in nb.cells:
        if cell.cell_type == "code":
            compile(TransformerManager().transform_cell(cell.source), path.name, "exec")


@pytest.mark.parametrize("name", ["data", "regions", "features", "models"])
def test_config_parses(name):
    assert yaml.safe_load((ROOT / "config" / f"{name}.yaml").read_text(encoding="utf-8"))


def test_every_district_mapped_once():
    cfg = yaml.safe_load((ROOT / "config" / "regions.yaml").read_text(encoding="utf-8"))
    districts = [d for ds in cfg["subdivisions"].values() for d in ds]
    aliases = [a.lower() for ds in cfg["subdivisions"].values() for al in ds.values() for a in al]
    assert len(districts) == len(set(districts)) == 36
    assert len(aliases) == len(set(aliases))


def test_case_year_is_held_out():
    cfg = yaml.safe_load((ROOT / "config" / "data.yaml").read_text(encoding="utf-8"))
    assert cfg["years"]["end"] < cfg["case_study_year"]

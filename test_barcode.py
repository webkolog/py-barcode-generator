import os
import importlib.util
from pathlib import Path
import pytest


def load_generator_module():
    module_path = Path(__file__).resolve().parent / "py-barcode-generator.py"
    spec = importlib.util.spec_from_file_location("py_barcode_generator", module_path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


gen = load_generator_module()


def test_code128_barcode_generation(tmp_path):
    output_path = tmp_path / "test_code128"
    filename = gen.generate_barcode("code128", "ABC-12345", str(output_path))

    assert os.path.exists(filename)
    assert filename.endswith(".png")


def test_ean13_barcode_generation(tmp_path):
    output_path = tmp_path / "test_ean13"
    filename = gen.generate_barcode("ean13", "5901234123457", str(output_path))

    assert os.path.exists(filename)
    assert filename.endswith(".png")


def test_invalid_ean13_raises_error(tmp_path):
    output_path = tmp_path / "test_ean13_invalid"
    with pytest.raises(ValueError):
        gen.generate_barcode("ean13", "123ABC", str(output_path))


def test_empty_data_raises_error(tmp_path):
    output_path = tmp_path / "test_empty"
    with pytest.raises(ValueError):
        gen.generate_barcode("code128", "   ", str(output_path))
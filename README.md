# PY Barcode Generator

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python: 3.x](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)
[![CI](https://github.com/webkolog/py-barcode-generator/actions/workflows/python-tests.yml/badge.svg)](https://github.com/webkolog/py-barcode-generator/actions)

**Version:** 2.0.0

**Created Date:** 2026-09-08

**Last Updated:** 2026-12-15

**Compatibility:** Python 3.x

**Created By:** Ali Candan ([@webkolog](https://github.com/webkolog))

**Website:** [http://webkolog.net](http://webkolog.net)

**Copyright:** (c) 2026 Ali Candan

**License:** MIT License ([http://mit-license.org](http://mit-license.org))

**PY Barcode Generator** is a lightweight Python tool that encodes user input into **Code 128** or **EAN-13** barcodes and exports them as high-resolution PNG images via Pillow, with optional inline preview support in IPython/Jupyter environments.

## What's New in v2.0.0

- Added **EAN-13** barcode support alongside **Code 128**.
- Added input validation for empty strings, unsupported formats, and non-numeric/invalid-length EAN-13 values.
- Expanded `pytest` test coverage and fixed GitHub Actions workflow indentation.

## Installation

Install the required Python packages using `pip`:

```bash
pip install python-barcode pillow ipython pytest

```

## Usage

### Running the Script

Execute the main script file to start the generator:

```bash
python py-barcode-generator.py

```

Follow the interactive prompts to choose the format (`code128` or `ean13`), enter the payload, and specify an output filename (defaults to `barcode_output.png`).

* **Code 128:** Supports alphanumeric strings and variable-length codes.
* **EAN-13:** Accepts 12 or 13 digits; the first 12 digits are used as payload and the 13th check digit is computed automatically.

### Code Overview

```python
import barcode
from barcode.writer import ImageWriter


def generate_barcode(barcode_type: str, data: str, output_file: str = "barcode_output") -> str:
    normalized_type = barcode_type.strip().lower()
    cleaned_data = data.strip()

    if normalized_type == "code128":
        code = barcode.get("code128", cleaned_data, writer=ImageWriter())
    elif normalized_type == "ean13":
        code = barcode.get("ean13", cleaned_data[:12], writer=ImageWriter())
    else:
        raise ValueError("Unsupported barcode format")

    return code.save(output_file)

```

### Running Tests

```bash
pytest

```

## Dependencies

* **python-barcode:** Library for generating standard barcode formats (`code128`, `ean13`).
* **Pillow (PIL):** Required by `ImageWriter` to render barcodes into image formats.
* **IPython:** Optional support for inline image rendering inside Jupyter/IPython environments.
* **pytest:** Test runner used for automated unit tests in CI.

## License

This PY Barcode Generator script is open-source software licensed under the [MIT license](https://mit-license.org/).

## Contributing

Contributions are welcome! If you find any bugs or have suggestions for improvements, feel free to open an issue or submit a pull request on the GitHub repository.

## Support

For questions or support regarding PY Barcode Generator, please refer to the project's GitHub repository or contact the author.
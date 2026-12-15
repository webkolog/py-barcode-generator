import barcode
from barcode.writer import ImageWriter


def display_if_ipython(filename: str) -> None:
    """Display the generated image if running inside IPython / Jupyter."""
    try:
        from IPython import get_ipython
        from IPython.display import Image, display

        if get_ipython() is not None:
            display(Image(filename=filename))
    except ImportError:
        pass


def generate_barcode(
    barcode_type: str,
    data: str,
    output_file: str = "barcode_output",
) -> str:
    """Generate a barcode ('code128' or 'ean13') and return the saved file path."""
    normalized_type = barcode_type.strip().lower()
    cleaned_data = data.strip()

    if not cleaned_data:
        raise ValueError("Barkod verisi boş olamaz.")

    if normalized_type == "code128":
        code_obj = barcode.get("code128", cleaned_data, writer=ImageWriter())
    elif normalized_type == "ean13":
        if not cleaned_data.isdigit() or len(cleaned_data) not in (12, 13):
            raise ValueError("EAN-13 için 12 veya 13 haneli sayısal veri girilmelidir.")
        # EAN13 uses the first 12 digits and calculates the 13th check digit automatically
        ean_payload = cleaned_data[:12]
        code_obj = barcode.get("ean13", ean_payload, writer=ImageWriter())
    else:
        raise ValueError("Desteklenmeyen barkod formatı. 'code128' veya 'ean13' seçin.")

    return code_obj.save(output_file)


def main() -> None:
    print("=== PY Barcode Generator v2.0.0 ===")
    print("Desteklenen formatlar: code128, ean13")

    barcode_type = input("Barkod formatını seçin (code128 / ean13) [varsayılan: code128]: ").strip()
    if not barcode_type:
        barcode_type = "code128"

    user_data = input("Barkod verisini girin: ").strip()
    output_name = input("Çıktı dosya adı (uzantısız) [varsayılan: barcode_output]: ").strip()
    if not output_name:
        output_name = "barcode_output"

    try:
        saved_path = generate_barcode(barcode_type, user_data, output_name)
        print(f"Barkod başarıyla oluşturuldu: {saved_path}")
        display_if_ipython(saved_path)
    except ValueError as exc:
        print(f"Hata: {exc}")


if __name__ == "__main__":
    main()
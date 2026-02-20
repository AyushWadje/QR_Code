import qrcode
import argparse
import sys

def generate_qr(
    data: str,
    filename: str = "qr_code.png",
    fill_color: str = "black",
    back_color: str = "white",
    box_size: int = 10,
    border: int = 4
) -> None:
    """
    Generates a QR code image from the provided data.

    Args:
        data (str): The data to encode in the QR code.
        filename (str): The name of the output file.
        fill_color (str): The color of the QR code.
        back_color (str): The background color of the QR code.
        box_size (int): The size of each box in the QR code grid.
        border (int): The thickness of the border (in boxes).

    Raises:
        Exception: If an error occurs during QR code generation.
    """
    # Set version to None and use fit=True to automatically determine the version
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=box_size,
        border=border,
    )
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color=fill_color, back_color=back_color)
    img.save(filename)
    print(f"QR code generated successfully and saved to {filename}")

def main():
    parser = argparse.ArgumentParser(description="Generate a QR code.")
    parser.add_argument("--data", required=True, help="The data or URL to encode.")
    parser.add_argument("--output", default="qr_code.png", help="Output filename (default: qr_code.png)")
    parser.add_argument("--fill_color", default="black", help="Fill color (default: black)")
    parser.add_argument("--back_color", default="white", help="Background color (default: white)")
    parser.add_argument("--box_size", type=int, default=10, help="Box size (default: 10)")
    parser.add_argument("--border", type=int, default=4, help="Border size (default: 4)")

    args = parser.parse_args()

    try:
        generate_qr(
            args.data,
            args.output,
            args.fill_color,
            args.back_color,
            args.box_size,
            args.border
        )
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()

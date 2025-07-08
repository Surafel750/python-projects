"""Generate QR codes from any text or URL and save as PNG."""
import sys
import qrcode


def generate_qr(data: str, output: str = 'qrcode.png', fill: str = 'black') -> None:
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color=fill, back_color='white')
    img.save(output)
    print(f"QR code saved → {output}")


if __name__ == '__main__':
    data = ' '.join(sys.argv[1:]) if len(sys.argv) > 1 else input("Enter text or URL: ")
    output = input("Output file [qrcode.png]: ").strip() or 'qrcode.png'
    generate_qr(data, output)

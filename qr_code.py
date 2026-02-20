import qrcode

def generate_qr_code(data, version=1, box_size=5, border=5, fill_color='black', back_color='white'):
    """
    Generates a QR code image from the given data.
    """
    qr = qrcode.QRCode(version=version, box_size=box_size, border=border)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color=fill_color, back_color=back_color)
    return img

if __name__ == "__main__":
    Linkin_link = "https://www.linkedin.com/in/ayush-wadje-a897a9234/"
    img = generate_qr_code(Linkin_link)
    img.save('linkedin_qr.png')
    # The version parameter is an integer from 1 to 40 that controls the size of the QR code.
    # The box_size parameter controls how many pixels each “box” of the QR code is.
    # The border parameter controls how many boxes thick the border should be.

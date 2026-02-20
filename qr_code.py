import qrcode
QR_VERSION = 1
QR_BOX_SIZE = 5
QR_BORDER = 5

LINKEDIN_LINK = "https://www.linkedin.com/in/ayush-wadje-a897a9234/"

qr = qrcode.QRCode(version=QR_VERSION, box_size=QR_BOX_SIZE, border=QR_BORDER)
qr.add_data(LINKEDIN_LINK)
qr.make()

img = qr.make_image(fill_color = 'black', back_color = 'white')
img.save('linkedin_qr.png')
#The version parameter is an integer from 1 to 40 that controls the size of the QR code.
#The box_size parameter controls how many pixels each “box” of the QR code is.
#The border parameter controls how many boxes thick the border should be.
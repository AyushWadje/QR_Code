import qrcode
Linkin_link ="https://www.linkedin.com/in/ayush-wadje-a897a9234/"


qr = qrcode.QRCode(version = None, box_size = 5, border = 5)
qr.add_data(Linkin_link)
qr.make(fit=True)

img = qr.make_image(fill_color = 'black', back_color = 'white')
img.save('linkedin_qr.png')
#The version parameter is an integer from 1 to 40 that controls the size of the QR code.
#The box_size parameter controls how many pixels each “box” of the QR code is.
#The border parameter controls how many boxes thick the border should be.
# import qrcode

# qr = qrcode.make('i am uday')
# qr.save('uday.png')


import qrcode

data = "https://google.com"
qr = qrcode.QRcode(
    version=1,
    error_correction = qrcode.contants.ERROR_CORRECTION_H,
    box_size = 6,
    border = 9,
)

qr.add_data(data)
qr.make(fit=True)

qr = make_image("")
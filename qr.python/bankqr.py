# import qrcode

# data = "https://www.nabilbank.com/"
# qr = qrcode.QRcode(
#     version = 1,
#     error_correction = qrcode.contants.ERROR_CORRECTION_H,
#     box_size = 6,
#     border = 9,
# )
# qr.add_data("account no = 00841017504324""account name = uday shah""bank code:NARBPNKA")
# qr.make(fit = True)
# qr = make_image(fill_color="black",back_color="white")


import qrcode

#  Data to encode
data = (
    "account no = 00841017504324\n"
    "account name = uday shah\n"
    "bank code = NARBPNKA\n"
    "bank website = https://www.nabilbank.com/"
)

#  Create QR code instance
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,  # Fixed typo: 'contants' → 'constants'
    box_size=6,
    border=9,
)

#  Add data
qr.add_data(data)
qr.make(fit=True)

#  Generate image
img = qr.make_image(fill_color="black", back_color="white")  # Fixed: use 'img' not 'qr'

#  Save image
img.save("uday_bank_qr.png")
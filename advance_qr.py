import qrcode
from PIL import Image

qr=qrcode.QRCode(version=1,
                 error_correction=qrcode.constants.ERROR_CORRECT_H,
                 box_size=10,border=10,)
qr.add_data("https://youtu.be/FOGRHBp6lvM?si=k6h41bKQ4NgdEVkT")
qr.make(fit=True)
img=qr.make_image(fill_color="Red", back_color="Blue")
img.save("dummy_qr.png")

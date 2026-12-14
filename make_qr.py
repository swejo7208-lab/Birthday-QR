import qrcode
link="https://swejo7208-lab.github.io/Birthday-QR/"
qrcode.make(link).save("birthday_qr.png")
print("QR code generated successfully!")
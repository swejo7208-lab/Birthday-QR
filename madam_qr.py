import qrcode
link="https://swejo7208-lab.github.io/Birthday-QR/"
qrcode.make(link).save("madam_qr.png")
print("QR code generated successfully!")
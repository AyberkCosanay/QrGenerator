import pyqrcode

url = input("Enter QR Code URL: ")

qr = pyqrcode.create(url)
qr.svg('qr.svg', scale=5)

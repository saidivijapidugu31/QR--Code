import qrcode

text = input("Enter text or URL: ")

img = qrcode.make(text)

img.save("my_qrcode.png")

print("QR Code Generated Successfully!")

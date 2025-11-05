import qrcode

#taking UPI ID as a input
upi_id=input("enter your UPI id= ")

#upi://pay?pa=UPI_ID&apn=NAME&am=Amount&cu=CURRENCY&tn=MESSAGE

#Defining the payment URL based on the UPI ID and the payment app

url=f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'

#create qr codes for each payment app

qr=qrcode.make(url)

#save the qr code to image file

qr.save('qr.png')

#display the qr code 

qr.show()
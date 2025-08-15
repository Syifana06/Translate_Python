from googletrans import Translator
from googletrans import LANGUAGES

translator = Translator()
kata = (input("Masukkan Kalimat yang akan diterjemahkan: "))
detection = translator.detect(text=kata)
print ("Pilih bahasa tujuan : \n",
           "1. Bahasa Indonesia\n",
           "2. Bahasa Inggris\n",
           "3. Bahasa Jepang\n",
           "4. Bahasa Arab\n",
           "5. Bahasa Korea")
bahasa = (input("Masukkan nomor: "))
if (bahasa == "1"):
        result = translator.translate(kata, dest='id')
        print("Translate: ",result.text)
        print("ejaan: ",result.pronunciation)
        print("berasal dari bahasa : ",LANGUAGES[detection.lang])
        print("dengan kemiripan : ", detection.confidence * 100, "%")
elif (bahasa == "2"):
        result = translator.translate(kata, dest='en')
        print("Translate : ",result.text)
        print("ejaan : ",result.pronunciation)
        print("berasal dari bahasa : ",LANGUAGES[detection.lang])
        print("dengan kemiripan : ", detection.confidence * 100, "%")
elif (bahasa == "3"):
        result = translator.translate(kata, dest='ja')
        print("Translate : ",result.text)
        print("ejaan: ",result.pronunciation)
        print("berasal dari bahasa : ",LANGUAGES[detection.lang])
        print("dengan kemiripan : ", detection.confidence * 100, "%")
elif (bahasa == "4"):
        result = translator.translate(kata, dest='ar')
        print("Translate: ",result.text)
        print("ejaan: ",result.pronunciation)
        print("berasal dari bahasa : ",LANGUAGES[detection.lang])
        print("dengan kemiripan : ", detection.confidence * 100, "%")
elif (bahasa == "5"):
        result = translator.translate(kata, dest='ko')
        print("Translate: ",result.text)
        print("ejaan: ",result.pronunciation)
        print("berasal dari bahasa : ",LANGUAGES[detection.lang])
        print("dengan kemiripan : ", detection.confidence * 100, "%")
else :
        print("Error!!! Masukkan nomor dengan benar")
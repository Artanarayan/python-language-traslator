import os
import requests
from gtts import gTTS

text = input('Enter your text: ')

print("---Options---")
print("Hindi : hi")
print("Marathi : mr")
print("Bengali : bn")
print("Telugu : te")
code = input('Enter your code: ')

# ---- Translating the text into other language text
link = "https://api.mymemory.translated.net/get?q="+text+"&langpair=en|"+code
result = requests.get(link)
result = result.json()
transText = result['responseData']['translatedText']

print("Translated Text:",transText)

# Coverting translated text into sound
sound = gTTS(transText, lang=code)
sound.save("output.mp3")
os.system("output.mp3")
import pyshorteners
url = input("Enter the URL to shorten:")
shortener = pyshorteners.Shortener()
print("Shortened URL:",shortener.tinyurl.short(url))

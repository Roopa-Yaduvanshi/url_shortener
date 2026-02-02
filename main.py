from url_shortener import shorten_url

print("-" * 40)
print("🔗 URL Shortener")
print("-" * 40)

long_url = input("Enter the long URL: ")

short_url = shorten_url(long_url)

if short_url:
    print("\n✅ Shortened URL:")
    print(short_url)
else:
    print("\n❌ Failed to shorten the URL")

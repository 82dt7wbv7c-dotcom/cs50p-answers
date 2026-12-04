tweet = input("Input: ")

for t in tweet.lower():
    if t == "a" or t == "e" or t == "i" or t == "o" or t == "u":
        tweet = tweet.replace(t, "")

print(f"Output: {tweet}")

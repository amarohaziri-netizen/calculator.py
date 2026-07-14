def emoji_converter(message):
    emojis = {
        ":)": "😄",
        ":(": "😭",
        ":D": "😆",
        ";)": "😉",
        "<3": "❤️",
        "fire": "🔥",
        "star": "⭐",
        "ok": "👌",
    }

    words = message.split()
    output = []

    for word in words:
        normalized_word = word.lower()
        if word.startswith(":"):
            normalized_word = word.upper()
        output.append(emojis.get(normalized_word, emojis.get(word, word)))

    return " ".join(output)


print("Emoji Converter")
print("Shkruaj tekst. Per dalje, shkruaj 'exit'.")

while True:
    message = input("> ")

    if message.lower() == "exit":
        print("Programi u ndal.")
        break

    print(emoji_converter(message))

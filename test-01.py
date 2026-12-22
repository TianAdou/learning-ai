def long_words(words):
    return [s for s in words if len(s)>3]

print(long_words(["hello","hi","leno","world"]))


class Solution:
    def decryptMessage(self, s: str) -> str:
        tokens = s.split(' ')
        words = []
        for i in range(len(tokens)):
            words.append(decrypt_token(tokens[i]))
        return ' '.join(words)

def decrypt_token(token):
    sep_index = token.index('#')
    word = token[:sep_index]
    key = int(token[sep_index + 1:])
    key = key % 26
    result = ''
    for i in range(len(word)):
        code = ord(word[i]) - 97
        shifted = code - key
        if shifted < 0:
            shifted += 26
        result += chr(shifted + 97)
    return result

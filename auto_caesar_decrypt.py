
def caesar_decrypt(ciphertext, shift):
    plaintext = ""
    for char in ciphertext:
        if char.isalpha():
            ascii_offset = ord('A') if char.isupper() else ord('a')
            decrypted_char = chr((ord(char) - ascii_offset - shift) % 26 + ascii_offset)
            plaintext += decrypted_char
        else:
            plaintext += char
    return plaintext



def load_dictionary(filename):
    with open(filename, "r") as f:
        return set(word.strip().lower() for word in f)



def score_text(text, dictionary):
    words = text.lower().split()
    score = 0

    for word in words:
        cleaned = ''.join(c for c in word if c.isalpha())
        if cleaned in dictionary:
            score += 1

    return score


def auto_decrypt(ciphertext):

    dictionary = load_dictionary("common_words.txt")

    best_score = -1
    best_shift = None
    best_plaintext = ""

    # تجربة كل الشيفتات
    for shift in range(26):

        plaintext = caesar_decrypt(ciphertext, shift)

        score = score_text(plaintext, dictionary)

        if score > best_score:
            best_score = score
            best_shift = shift
            best_plaintext = plaintext

    # بعد ما نخلص التجارب
    if best_shift == 0:
        print("No good decryption found")
        return

    print("Detected shift:", best_shift)
    print(" " + best_plaintext)
# =======================
# Example Test
# =======================
if __name__ == "__main__":
    user_input = input("Enter encrypted message: ")
    auto_decrypt(user_input)
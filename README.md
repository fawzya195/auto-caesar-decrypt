# Auto Caesar Decrypt

A Python-based tool that automatically decrypts messages encoded with the Caesar Cipher without requiring the encryption key. The tool decrypts messages by testing all possible shifts and scoring results using dictionary-based word matching to identify the most plausible plaintext.

## Overview

This project demonstrates automated cryptanalysis of the Caesar Cipher by:

✔ Iterating through all possible shifts (0–25)  
✔ Decrypting the message for each shift  
✔ Scoring results using dictionary-based word matching  
✔ Selecting the shift with the highest score as the best candidate

If no meaningful decryption is found, the tool reports:
No good decryption found

## How It Works

1. The program loads a dictionary of common words.
2. Each decrypted variant is scored based on how many valid dictionary words it contains.
3. The shift producing the highest score is selected as the most plausible decryption.
4. If shift = 0 is chosen, it indicates either:
   - The message is not encrypted, or
   - No valid decryption match was found.

This approach avoids frequency analysis and relies purely on dictionary-based scoring for educational cryptographic experimentation.

## Usage

Run the script and enter the encrypted message:
Example input:
```bash
Khoor Zruog

Detected shift: 3
Hello World

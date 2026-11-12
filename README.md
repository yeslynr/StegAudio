# StegAudio

### Audio Steganography Using LSB and Classical Cryptography

StegAudio is an educational cybersecurity project developed in Python that demonstrates how text messages can be hidden and recovered inside uncompressed WAV audio files.

The application combines two techniques:

- **Caesar Cipher:** Applies a character shift to demonstrate classical encryption.
- **Least Significant Bit (LSB) Steganography:** Embeds binary information into audio data by modifying the least significant bits.

The objective is to demonstrate how cryptography and steganography can work together to transform and conceal information while introducing minimal changes to the original audio.

> **Security Notice:** StegAudio is an educational prototype. The Caesar cipher is not considered secure by modern cryptographic standards, and basic LSB steganography can be detected through steganalysis.

## System Architecture

StegAudio follows a modular structure that separates the encryption, encoding, decoding, and graphical interface components.

### Encoding Process

1. The user selects a compatible WAV audio file.
2. The user enters a text message and a Caesar cipher key.
3. The message is encrypted using the Caesar cipher.
4. A termination delimiter (`###`) is appended.
5. The encrypted message is converted into binary data.
6. The application checks whether the audio has enough capacity.
7. The message bits are embedded using LSB manipulation.
8. A new WAV file containing the hidden message is generated.

### Decoding Process

1. The application opens the generated WAV file.
2. It extracts the least significant bits from the audio data.
3. The extracted bits are reconstructed into bytes.
4. The decoder stops when it identifies the `###` delimiter.
5. The encrypted message is reconstructed.
6. The Caesar cipher is reversed using the provided key.
7. The original message is displayed in the graphical interface.

## Technologies

- Python
- Tkinter — Graphical User Interface
- `wave` — WAV audio processing
- `winsound` — Audio playback on Windows
- LSB — Audio steganography
- Caesar Cipher — Classical encryption

## Supported Audio Format

The current implementation supports uncompressed 16-bit PCM WAV audio files.

## Limitations

- The Caesar cipher does not provide modern cryptographic security.
- LSB steganography may be detected through statistical analysis.
- Lossy audio compression can damage or destroy embedded messages.
- The current termination delimiter (`###`) restricts messages containing that exact sequence.
- Audio playback currently depends on Windows-specific functionality.

## Project Status

**StegAudio v2.4 — Educational Prototype**

The current version includes a graphical interface for selecting audio files, hiding messages, recovering messages, and comparing original and modified audio through playback.

## Future Improvements

- Implement authenticated encryption.
- Replace the termination delimiter with a structured message-length header.
- Add integrity verification.
- Improve compatibility with additional operating systems.
- Introduce automated testing and steganalysis evaluation.



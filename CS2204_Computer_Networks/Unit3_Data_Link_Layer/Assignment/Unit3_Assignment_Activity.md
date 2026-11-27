# Troubleshooting a Frame Error With CRC and Selective Repeat ARQ

**Course:** CS 2204 Communications and Networking
**Student:** Nicanor Maswili
**Due:** December 2, 2026

This paper analyzes a 1200-bit frame with CRC remainder 1011, then applies Selective Repeat ARQ to eight frames.

## Part A: CRC Error Detection and Correction

### How CRC works

CRC treats a frame as a binary polynomial and divides it by an agreed generator using modulo-2 arithmetic (XOR). The sender appends N zero bits to the message (N is the degree of the generator), divides, and sends the message followed by the N-bit remainder, the CRC (Dordal, 2023, Section 7.4.1). The receiver divides the whole received frame by the same generator. A remainder of 0000 means no error was detected; any other remainder means the frame was corrupted.

Here the generator is x⁴ + x³ + x² + 1, which in binary is **11101**. It has degree 4, so the CRC is 4 bits long and the 1200-bit frame contains 1196 data bits plus the 4-bit CRC.

### Step 1: Is there an error?

Yes. The receiver's remainder is **1011**, not 0000, so the frame is definitely corrupted.

### Step 2: Can the error be located and corrected?

A received frame R(x) equals the transmitted codeword C(x) plus an error pattern E(x). Because C(x) divides exactly by the generator, the remainder depends only on the error: R(x) mod G(x) = E(x) mod G(x). This remainder is called the syndrome. If one bit is wrong, E(x) = xⁱ, so the syndrome tells us the position i.

I calculated xⁱ mod G(x) for every position:

**Table 1**

*Remainders Produced by a Single-Bit Error at Position i*

| Position i (from the right) | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| xⁱ mod G(x) | 0001 | 0010 | 0100 | 1000 | 1101 | 0111 | 1110 |

*Note.* The pattern repeats every 7 positions (x⁷ mod G(x) = 0001), so these seven values cover all 1200 positions.

The remainder **1011 does not appear in the table**, so no single-bit error can produce it. It cannot come from a double-bit error either: G(x) = (x + 1)(x³ + x + 1), and because of the (x + 1) factor every error with an even number of flipped bits leaves a remainder with an even number of 1s, while 1011 has three. The error therefore involves at least three bits, for example bits 0, 1, and 3 (since 0001 ⊕ 0010 ⊕ 1000 = 1011), but at least six other three-bit patterns inside the first seven positions give the same remainder, and the pattern repeats along the whole frame.

This is the key finding: **CRC detects this error but cannot correct it**, because many different error patterns share the remainder 1011. Multi-bit errors like this are typical of interference from nearby electrical equipment, which Dordal (2023, Section 7.4) notes usually corrupts several bits at once.

### Step 3: Correcting the frame

The correct frame is recovered the way real link protocols do it: the receiver **discards the damaged frame and requests retransmission** through ARQ, and the sender resends the original codeword (Dordal, 2023, Section 7.4). When the retransmitted frame arrives, the receiver divides it again; a remainder of 0000 confirms that the corrected frame is valid. If forward correction were required, the network would need an error-correcting code such as a Hamming code instead of a plain CRC (Sudhakar Atchala, 2021).

### Worked example

To show the whole process, I applied the same generator to a short 10-bit message, 1101011011.

1. Sender: 1101011011 followed by 0000, divided by 11101, gives remainder **1000**, so the transmitted codeword is 1101011011**1000**.
2. Noise flips bits 0, 1, and 3, so the receiver gets 11010110110011.
3. Receiver division:

```
11010110110011   received frame
11101            XOR
00111110110011
  11101          XOR
00000100110011
     11101       XOR
00000011100011
      11101      XOR
00000000001011   remainder = 1011, error detected
```

4. If the error is assumed to be the smallest burst matching the syndrome, bits 0, 1, and 3, correction is R ⊕ E = 11010110110011 ⊕ 00000000001011 = **11010110111000**, the original codeword, which divides with remainder 0000. Because other patterns match too, the safe practice is still to discard the frame and request it again.

All divisions were verified in Python.

## Part B: Selective Repeat ARQ

In Selective Repeat ARQ, the receiver accepts and buffers correct frames even when they arrive out of order, acknowledges each one, and asks the sender to resend only the frames that are missing (Simplilearn, 2022). Go-Back-N, by contrast, resends everything after a lost frame.

The sender transmits frames 0 to 7. The receiver gets frames **2, 4, and 7** and buffers them; frames **0, 1, 3, 5, and 6** are lost or damaged.

**Table 2**

*Receiver State After the Window of Eight Frames*

| Frame | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Status | Missing | Missing | Buffered | Missing | Buffered | Missing | Missing | Buffered |

**Cumulative acknowledgment.** A cumulative ACK confirms that every frame up to a point has arrived in order (Dordal, 2023, Section 8.2). Here frame 0, the very first frame, is missing, so no frame can be acknowledged cumulatively. Using the common convention that the ACK number names the next frame the receiver expects, the cumulative acknowledgment is **ACK 0**. Frames 2, 4, and 7 receive individual acknowledgments so the sender does not resend them.

**Expected next sequence number.** The receiver's window still starts at frame **0**, so the next frame expected, and the first one the sender transmits, is frame 0. The sender then resends only frames **0, 1, 3, 5, and 6**. Once all five arrive, the receiver delivers frames 0 to 7 in order, the cumulative acknowledgment jumps to **ACK 8**, and the window slides forward so the next new frame is 8.

**Sequence number note.** With a window of 8, Selective Repeat needs at least 2 × 8 = 16 sequence numbers (4 bits). Otherwise a retransmitted old frame 0 could be mistaken for a new frame 0 (Simplilearn, 2022).

## Conclusion

The remainder 1011 proves a multi-bit error that CRC detects but cannot repair, so retransmission is the fix. Selective Repeat makes it efficient: the cumulative ACK stays at 0, the next expected frame is 0, and only five frames are resent.

## References

Dordal, P. L. (2023). *An introduction to computer networks* (2nd ed.). http://intronetworks.cs.luc.edu/current2/html/index.html

Simplilearn. (2022, June 22). *Selective repeat ARQ explained* [Video]. YouTube. https://www.youtube.com/watch?v=dUX8A6VTqdk

Sudhakar Atchala. (2021, May 11). *Hamming code || Error detection and error correction* [Video]. YouTube. https://www.youtube.com/watch?v=cb0T4UE0c4w

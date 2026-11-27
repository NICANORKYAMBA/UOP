# Troubleshooting a Frame Error With CRC and Selective Repeat ARQ

**Course:** CS 2204 Communications and Networking
**Student:** Nicanor Maswili
**Due:** December 2, 2026

This paper diagnoses a CRC error in a 1200-bit frame and applies Selective Repeat ARQ.

## Part A: CRC Error Detection and Correction

### How CRC works

CRC treats a frame as a binary polynomial and divides it by an agreed generator using modulo-2 arithmetic (XOR). The sender appends N zero bits (N is the generator's degree), divides, and sends the message followed by the N-bit remainder, the CRC (Dordal, 2023, Section 7.4.1). The receiver divides the whole frame by the same generator; a remainder of 0000 means no detected error.

The generator x⁴+x³+x²+1 is **11101** in binary. Its degree is 4, so the 1200-bit frame holds 1196 data bits plus a 4-bit CRC.

### Step 1: Is there an error?

Yes. The remainder is **1011**, not 0000, so the frame is corrupted.

### Step 2: Can the error be located and corrected?

A received frame R(x) equals the transmitted codeword C(x) plus an error pattern E(x). Because C(x) divides exactly, R(x) mod G(x) = E(x) mod G(x): this remainder, the syndrome, depends only on the error. If one bit is wrong, E(x) = xⁱ, and the syndrome reveals position i.

I calculated xⁱ mod G(x) for every position:

**Table 1**

*Remainders Produced by a Single-Bit Error at Position i*

| Position i (from the right) | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| xⁱ mod G(x) | 0001 | 0010 | 0100 | 1000 | 1101 | 0111 | 1110 |

*Note.* The pattern repeats every 7 positions (x⁷ mod G(x) = 0001), so these seven values cover all 1200 positions.

The remainder **1011 does not appear in the table**, so no single-bit error can produce it. It cannot come from a double-bit error either: G(x) = (x+1)(x³+x+1), and because of the (x+1) factor every error with an even number of flipped bits leaves a remainder with an even number of 1s, while 1011 has three. The error therefore flips at least three bits, such as bits 0, 1, and 3 (0001 ⊕ 0010 ⊕ 1000 = 1011); six other three-bit patterns in the first seven positions give the same remainder, and they repeat along the frame.

Key finding: **CRC detects this error but cannot locate it with certainty**, because many error patterns share the remainder 1011. Such multi-bit errors are typical of interference from nearby electrical equipment, which Dordal (2023, Section 7.4) notes arrives in bursts.

### Step 3: Calculating the correct frame

Since the syndrome equals E(x) mod G(x), the only error pattern shorter than the generator is E = 1011 itself, which sits in the last four bits of the frame (bits 1197, 1199, and 1200 counted from the left), the CRC field. Removing it gives the corrected frame:

**Corrected frame = received frame ⊕ 000…0001011** (1196 zeros, then 1011)

The 1196 data bits stay unchanged, and the received CRC field is XORed with 1011. Checking: (R ⊕ E) mod G = 1011 ⊕ 1011 = **0000**, so the result is a valid codeword. However, other three-bit patterns give the same syndrome, so this frame is not guaranteed. Link protocols therefore discard the frame and request it again through ARQ, then check that the resent frame divides to 0000 (Dordal, 2023, Section 7.4). Guaranteed correction would need an error-correcting code such as a Hamming code (Dordal, 2023, Section 7.4.2; Sudhakar Atchala, 2021).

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

4. Applying Step 3: 11010110110011 ⊕ 00000000001011 = **11010110111000**, the original codeword, which divides with remainder 0000.

## Part B: Selective Repeat ARQ

In Selective Repeat ARQ, the receiver accepts and buffers correct frames even when they arrive out of order, acknowledges each one, and asks the sender to resend only the frames that are missing (Simplilearn, 2022).

The sender transmits frames 0 to 7. The receiver gets frames **2, 4, and 7** and buffers them; frames **0, 1, 3, 5, and 6** are lost or damaged.

**Table 2**

*Receiver State After the Window of Eight Frames*

| Frame | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Status | Missing | Missing | Buffered | Missing | Buffered | Missing | Missing | Buffered |

**Cumulative acknowledgment.** A cumulative ACK confirms that every frame up to a point has arrived in order (Dordal, 2023, Section 8.2). Frame 0, the very first frame, is missing, so no frame can be acknowledged cumulatively. Using the convention that the ACK number names the next frame the receiver expects, the cumulative acknowledgment is **ACK 0**. Under Dordal's convention, where ACK[N] means all frames up to N arrived, no new cumulative ACK can be sent yet; both readings say the same thing. Frames 2, 4, and 7 receive individual acknowledgments so the sender does not resend them.

**Expected next sequence number.** The receiver's window still starts at frame **0**, so frame 0 is expected next and is the first frame resent, followed only by **1, 3, 5, and 6**. Once all five arrive, the receiver delivers frames 0 to 7 in order, the cumulative acknowledgment jumps to **ACK 8** (ACK[7] in Dordal's notation), and the window slides forward so the next new frame is 8.

**Sequence number note.** With a window of 8, Selective Repeat needs at least 2 × 8 = 16 sequence numbers (4 bits). Otherwise a retransmitted old frame 0 could be mistaken for a new frame 0 (Simplilearn, 2022).

## Conclusion

The remainder 1011 proves a multi-bit error. Removing the syndrome from the CRC field gives a valid frame, but retransmission is the reliable fix. Selective Repeat makes it efficient: the cumulative ACK stays at 0, the next expected frame is 0, and only five frames are resent.

## References

Dordal, P. L. (2023). *An introduction to computer networks* (2nd ed.). http://intronetworks.cs.luc.edu/current2/html/index.html

Simplilearn. (2022, June 22). *Selective repeat ARQ explained* [Video]. YouTube. https://www.youtube.com/watch?v=dUX8A6VTqdk

Sudhakar Atchala. (2021, May 11). *Hamming code || Error detection and error correction* [Video]. YouTube. https://www.youtube.com/watch?v=cb0T4UE0c4w

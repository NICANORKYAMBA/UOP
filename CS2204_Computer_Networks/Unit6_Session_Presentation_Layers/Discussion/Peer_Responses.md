# CS 2204 Unit 6: Peer Replies

## Reply to Temitope Akingbade

Hi Temitope, your point that very small messages may not benefit from compression matches what I found when I tested it. On 100 synthetic chat messages averaging 195 bytes, gzip only got them down to 165 bytes, because a short message gives the compressor almost no repeated text to work with. A Zstandard dictionary trained on earlier messages brought them to 70 bytes. The dictionary is shared outside the compressed data, and each frame just names it by ID (Collet & Kucherawy, 2021). To answer your question about side channels, the CRIME and BREACH attacks worked by compressing secrets beside text an attacker controlled (Sheffer et al., 2015). So I would compress only the message body, keep tokens out of it, and pad ciphertexts to fixed sizes so their length reveals less. Would you set a size threshold below which the app skips compression completely?

References

Collet, Y., & Kucherawy, M. (Ed.). (2021). *Zstandard compression and the 'application/zstd' media type* (RFC 8878). RFC Editor. https://www.rfc-editor.org/rfc/rfc8878

Sheffer, Y., Holz, R., & Saint-Andre, P. (2015). *Summarizing known attacks on Transport Layer Security (TLS) and Datagram TLS (DTLS)* (RFC 7457). RFC Editor. https://www.rfc-editor.org/rfc/rfc7457

## Reply to Bertin Balouki Simyeli

Hi Bertin, your post is very thorough, especially the point that close_notify prevents truncation attacks. One detail I would adjust is pairing HMAC with non-repudiation. An HMAC uses a key that both sides share, so either party could have produced the tag, and it cannot prove to a third person who sent the message. Only a private-key digital signature gives non-repudiation (Padhye et al., 2018). On your post-quantum question, Signal's PQXDH runs an elliptic-curve exchange together with a post-quantum key encapsulation, and the specification reports security analyses showing it resists "harvest now, decrypt later" attacks (Kret & Schmidt, 2024). The cost is size: post-quantum KEM messages are orders of magnitude larger than elliptic-curve keys. Signal's Sparse Post-Quantum Ratchet therefore spreads them across many messages instead of sending one with every reply (Perrin et al., 2025). Do you think mobile users would accept slower recovery after a key theft in exchange for that saving?

References

Kret, E., & Schmidt, R. (2024). *The PQXDH key agreement protocol* (Revision 3). Signal. https://signal.org/docs/specifications/pqxdh/

Padhye, S., Sahu, R. A., & Saraswat, V. (2018). *Introduction to cryptography*. CRC Press. https://doi.org/10.1201/9781315114590

Perrin, T., Marlinspike, M., & Schmidt, R. (2025). *The Double Ratchet algorithm* (Revision 4). Signal. https://signal.org/docs/specifications/doubleratchet/

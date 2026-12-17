# Securing a Web App and a Peer-to-Peer Messenger

**Course:** CS 2204 Communications and Networking
**Student:** Nicanor Maswili
**Due:** December 23, 2026

## 1. TLS Across the Web Application Tiers

I would run TLS 1.3 on every hop (browser, load balancer, application servers, database), with mutual TLS internally so each tier proves its identity by certificate.

- **Establishment:** TLS 1.3 needs one round trip, encrypts every handshake message after ServerHello, and allows only key exchanges with forward secrecy (Rescorla, 2018, Sections 1.2 and 2).
- **Maintenance:** after a full handshake the server issues tickets for resumption with a pre-shared key (PSK) (Rescorla, 2018, Section 2.2). In my OpenSSL 3.6.5 test, the second connection printed "Reused, TLSv1.3", skipped the certificate chain, and read 1,329 handshake bytes instead of 1,844. Long-lived database links send KeyUpdate to rotate keys (Rescorla, 2018, Section 4.6.3). I would disable 0-RTT for write requests, because that data can be replayed and is not forward secret (Rescorla, 2018, Section 2.3).
- **Termination:** each side sends close_notify (Rescorla, 2018, Section 6.1), and tickets expire. My test server advertised a 7,200-second lifetime.

**Scalability:** terminating TLS at the load balancer saves CPU, but all nodes must share ticket keys or resumption fails after a reroute, and connection pooling avoids a handshake per query. **Compatibility:** older clients may lack 1.3, so I would allow TLS 1.2 with forward-secret suites only.

## 2a. Compression for the Messenger

Chat text needs lossless compression; lossy methods suit only media such as images (Prof. Saleh Oqeili Lectures, 2020). Short messages give a compressor little history, so I would use Zstandard with a trained dictionary. Peers would get the dictionary out of band, and each frame names it by Dictionary_ID (Collet & Kucherawy, 2021, Sections 3.1.1.1 and 5). On 100 synthetic JSON messages averaging 195 bytes, gzip reached 165, plain zstd 162, and zstd with a 4 KB dictionary 70, though real chat varies more. Compression must precede encryption, but compressing secrets beside attacker-chosen text enabled the CRIME and BREACH attacks (Sheffer et al., 2015, Section 2.6), so I would compress only message bodies and pad ciphertexts to fixed sizes.

## 2b. End-to-End Encryption Without a Central Server

- **Key agreement:** X3DH lets Alice start a session while Bob is offline, using prekeys he published earlier (Marlinspike & Perrin, 2016). Peers could publish prekeys in a distributed hash table.
- **Per-message keys:** the Double Ratchet gives every message a fresh key that is deleted after use and recovers from key theft (Perrin et al., 2025).
- **Ciphers:** messages use AES-256-GCM, the longest AES key option (Padhye et al., 2018, Section 7.6). Public-key steps only exchange the symmetric keys, which is hybrid encryption (Stohrer & Lugrin, 2023).
- **Groups:** MLS handles groups of thousands, with rekeying cost logarithmic in group size (Barnes et al., 2023).

Without certificate authorities, users verify key fingerprints. Signatures give authentication and non-repudiation (Padhye et al., 2018, Section 10.3), yet X3DH deliberately keeps deniability (Marlinspike & Perrin, 2016).

**Question:** Should a messenger give up the non-repudiation that digital signatures offer so that users keep deniability, and who benefits from each choice?

## References

Barnes, R., Beurdouche, B., Robert, R., Millican, J., Omara, E., & Cohn-Gordon, K. (2023). *The Messaging Layer Security (MLS) protocol* (RFC 9420). RFC Editor. https://www.rfc-editor.org/rfc/rfc9420

Collet, Y., & Kucherawy, M. (Ed.). (2021). *Zstandard compression and the 'application/zstd' media type* (RFC 8878). RFC Editor. https://www.rfc-editor.org/rfc/rfc8878

Marlinspike, M., & Perrin, T. (2016). *The X3DH key agreement protocol* (Revision 1). Signal. https://signal.org/docs/specifications/x3dh/

Padhye, S., Sahu, R. A., & Saraswat, V. (2018). *Introduction to cryptography*. CRC Press. https://doi.org/10.1201/9781315114590

Perrin, T., Marlinspike, M., & Schmidt, R. (2025). *The Double Ratchet algorithm* (Revision 4). Signal. https://signal.org/docs/specifications/doubleratchet/

Prof. Saleh Oqeili Lectures. (2020, June 2). *Data compression techniques* [Video]. YouTube. https://www.youtube.com/watch?v=3hIdN-wZowM

Rescorla, E. (2018). *The Transport Layer Security (TLS) protocol version 1.3* (RFC 8446). RFC Editor. https://www.rfc-editor.org/rfc/rfc8446

Sheffer, Y., Holz, R., & Saint-Andre, P. (2015). *Summarizing known attacks on Transport Layer Security (TLS) and Datagram TLS (DTLS)* (RFC 7457). RFC Editor. https://www.rfc-editor.org/rfc/rfc7457

Stohrer, C., & Lugrin, T. (2023). Asymmetric encryption. In V. Mulder, A. Mermoud, V. Lenders, & B. Tellenbach (Eds.), *Trends in data protection and encryption technologies* (pp. 11–14). Springer. https://doi.org/10.1007/978-3-031-33386-6_3

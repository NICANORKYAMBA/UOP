# Securing a Web App and a Peer-to-Peer Messenger

**Course:** CS 2204 Communications and Networking
**Student:** Nicanor Maswili
**Due:** December 23, 2026

## 1. TLS Across the Web Application Tiers

I would run TLS 1.3 on every hop: browser, load balancer, application servers, and database.

- **Establishment:** the client sends ClientHello with an ECDHE key share; the server replies with ServerHello and its share, then encrypted Certificate, CertificateVerify, and Finished messages. On internal hops the server adds CertificateRequest, so the client also proves its identity. It takes one round trip, and every public-key exchange is forward secret (Rescorla, 2018, Sections 1.2 and 2).
- **Maintenance:** after a full handshake the server issues tickets for resumption with a pre-shared key (PSK) (Rescorla, 2018, Section 2.2). In my OpenSSL test, the second connection printed "Reused, TLSv1.3" and skipped the certificate chain. Long-lived database links send KeyUpdate to rotate keys (Rescorla, 2018, Section 4.6.3). 0-RTT stays off for writes, since early data can be replayed (Rescorla, 2018, Section 2.3).
- **Termination:** each side sends close_notify (Rescorla, 2018, Section 6.1), and tickets expire (7,200 seconds in my test).

**Scalability:** terminating TLS at the load balancer saves CPU, but every node needs the shared ticket keys or resumption fails after rerouting; connection pooling avoids a handshake per query. **Compatibility:** older clients may lack 1.3, so I would allow TLS 1.2 with forward-secret suites only.

## 2a. Compression for the Messenger

Chat text needs lossless compression; lossy methods suit media such as images (Prof. Saleh Oqeili Lectures, 2020). Short messages give a compressor little history, so I use Zstandard with a trained dictionary. Peers share the dictionary out of band, and each frame names its Dictionary_ID (Collet & Kucherawy, 2021, Sections 3.1.1.1 and 5). In my test, 100 synthetic 195-byte messages shrank to 165 bytes with gzip and 70 with dictionary zstd; real chat varies more. Compression must precede encryption, but compressing secrets beside attacker-chosen text enabled the CRIME and BREACH attacks (Sheffer et al., 2015, Section 2.6), so I would compress only message bodies and pad ciphertexts to fixed sizes.

## 2b. End-to-End Encryption Without a Central Server

I measure the design against the four goals in Padhye et al. (2018, Section 1.2): confidentiality, integrity, authentication, and non-repudiation.

- **Key agreement:** X3DH lets Alice start a session while Bob is offline, using prekeys he published earlier (Marlinspike & Perrin, 2016). A distributed hash table can hold the prekeys.
- **Per-message keys:** the Double Ratchet gives every message a fresh key that is deleted after use and recovers from key theft (Perrin et al., 2025).
- **Ciphers:** AES-256-GCM, the longest AES key (Padhye et al., 2018, Section 7.6), gives confidentiality, and its tag checks integrity like a MAC (Padhye et al., 2018, Section 8.2.3). Public-key steps only exchange symmetric keys, which is hybrid encryption (Stohrer & Lugrin, 2023).

Without certificate authorities, users authenticate by comparing key fingerprints. Signatures would add non-repudiation (Padhye et al., 2018, Section 10.3), yet X3DH deliberately keeps deniability (Marlinspike & Perrin, 2016).

**Question:** Should a messenger trade the non-repudiation of digital signatures for deniability, and who benefits from each choice?

## References

Collet, Y., & Kucherawy, M. (Ed.). (2021). *Zstandard compression and the 'application/zstd' media type* (RFC 8878). RFC Editor. https://www.rfc-editor.org/rfc/rfc8878

Marlinspike, M., & Perrin, T. (2016). *The X3DH key agreement protocol* (Revision 1). Signal. https://signal.org/docs/specifications/x3dh/

Padhye, S., Sahu, R. A., & Saraswat, V. (2018). *Introduction to cryptography*. CRC Press. https://doi.org/10.1201/9781315114590

Perrin, T., Marlinspike, M., & Schmidt, R. (2025). *The Double Ratchet algorithm* (Revision 4). Signal. https://signal.org/docs/specifications/doubleratchet/

Prof. Saleh Oqeili Lectures. (2020, June 2). *Data compression techniques* [Video]. YouTube. https://www.youtube.com/watch?v=3hIdN-wZowM

Rescorla, E. (2018). *The Transport Layer Security (TLS) protocol version 1.3* (RFC 8446). RFC Editor. https://www.rfc-editor.org/rfc/rfc8446

Sheffer, Y., Holz, R., & Saint-Andre, P. (2015). *Summarizing known attacks on Transport Layer Security (TLS) and Datagram TLS (DTLS)* (RFC 7457). RFC Editor. https://www.rfc-editor.org/rfc/rfc7457

Stohrer, C., & Lugrin, T. (2023). Asymmetric encryption. In V. Mulder, A. Mermoud, V. Lenders, & B. Tellenbach (Eds.), *Trends in data protection and encryption technologies* (pp. 11–14). Springer. https://doi.org/10.1007/978-3-031-33386-6_3

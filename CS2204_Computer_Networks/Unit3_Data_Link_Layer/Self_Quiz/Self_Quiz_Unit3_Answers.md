# CS 2204 Self-Quiz Unit 3: Answers and Reasons

| Q | Answer | Why |
|---|---|---|
| 1 | By performing division operation | The receiver divides the frame by the generator; a non-zero remainder means an error |
| 2 | Framing and error control | HDLC frames data with flags and uses sequence numbers and ACKs for error and flow control |
| 3 | FALSE | ARQ does not fix corrupted data; it detects loss or damage and asks for retransmission |
| 4 | Utilizing a Request-To-Send/Clear-To-Send (RTS/CTS) handshake | RTS/CTS reserves the channel so hidden stations stay quiet |
| 5 | Medium Access Control (less certain) | MAC holds the hardware addresses and checks the frame CRC (FCS). LLC handles flow control and multiplexing. If marked wrong, the key wants LLC |

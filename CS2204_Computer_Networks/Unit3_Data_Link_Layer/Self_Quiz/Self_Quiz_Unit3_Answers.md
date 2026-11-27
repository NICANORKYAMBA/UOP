# CS 2204 Self-Quiz Unit 3: Answers and Reasons

| Q | Answer | Why |
|---|---|---|
| 1 | By performing division operation | The receiver divides the frame by the generator; a non-zero remainder means an error |
| 2 | Framing and error control | HDLC frames data with flags and uses sequence numbers and ACKs for error and flow control |
| 3 | FALSE | ARQ does not fix corrupted data; it detects loss or damage and asks for retransmission |
| 4 | Utilizing a Request-To-Send/Clear-To-Send (RTS/CTS) handshake | RTS/CTS reserves the channel so hidden stations stay quiet |
| 5 | Medium Access Control (less certain) | MAC holds the hardware addresses and checks the frame CRC (FCS). LLC handles flow control and multiplexing. If marked wrong, the key wants LLC |

## Part 2: 15-question review section

| Q | Answer | Why |
|---|---|---|
| 1 | FALSE | Logical addressing and routing belong to the network layer |
| 2 | 4G LTE | Cellular networks span wide areas; Ethernet, Wi-Fi and Bluetooth are LAN/PAN |
| 3 | Handling signal attenuation and minimizing noise interference | The physical layer deals with signals, not routing or encryption |
| 4 | TRUE | Fiber carries light, so EMI does not affect it |
| 5 | To provide reliable, connection-oriented communication | TCP's role |
| 6 | Fiber-optic transmission | Low loss over long distances |
| 7 | To transfer data between devices | Definition of data communication |
| 8 | To regulate the flow of data between sender and receiver | Stops a fast sender from overwhelming a slow receiver |
| 9 | Data encoding techniques | How bits become signals (NRZ, Manchester) |
| 10 | Switch | Forwards frames only to the right port |
| 11 | Internet Layer | IP routes packets across networks |
| 12 | Centralized control | Servers manage resources for clients |
| 13 | Size and flexibility of the transmission media | Tight space needs thin, bendable cable |
| 14 | Checksumming | The technique named after checksums |
| 15 | Error detection | CRC detects corrupted frames |

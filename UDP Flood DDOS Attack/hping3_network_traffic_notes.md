# Hping3 and Network Traffic Notes

## 1. Hping3 Command Structure

```bash
hping3 [options] [target IP]
```

For controlled UDP packet testing:

```bash
hping3 --udp -p 53 -d 1024 -c 10 192.168.0.101
```

## 2. Command Arguments

| Argument | Meaning |
|---|---|
| `hping3` | Packet-generation and network-testing tool |
| `--udp` | Uses UDP packets |
| `-p 53` | Destination UDP port 53 (DNS) |
| `-d 1024` | UDP data payload size: 1024 bytes |
| `-c 10` | Sends 10 packets, then stops |
| `192.168.0.101` | Destination IP address |

> Use a target machine and network that you own or are explicitly authorized to test. Avoid unrestricted flood mode (`--flood`), which sends packets as fast as possible and can disrupt network services.

## 3. Common Payload Sizes

The `-d` option sets the payload size in bytes.

| Value | Payload size |
|---:|---:|
| `64` | 64 bytes |
| `128` | 128 bytes |
| `256` | 256 bytes |
| `512` | 512 bytes |
| `1024` | 1 KB |
| `1400` | 1400 bytes |
| `1472` | 1472 bytes |

**Note:** These values describe the data payload, not the complete packet. Network headers add additional bytes. The maximum practical payload depends on the network's MTU and whether fragmentation occurs.

## 4. Common Website and Network Ports

| Port | Protocol | Service |
|---:|---|---|
| `53` | UDP/TCP | DNS — domain name resolution |
| `80` | TCP | HTTP — unencrypted web traffic |
| `443` | TCP | HTTPS — encrypted web traffic |
| `443` | UDP | QUIC / HTTP/3 — modern web transport |

### How These Ports Relate to Websites

When a user visits a website:

1. DNS commonly uses port 53 to resolve the domain name to an IP address.
2. HTTP commonly uses TCP port 80.
3. HTTPS commonly uses TCP port 443.
4. HTTP/3 uses QUIC over UDP port 443.

## 5. Example: Controlled UDP Packet Test

```bash
hping3 --udp -p 53 -d 1024 -c 10 192.168.0.101
```

This sends 10 UDP packets, each with a 1024-byte data payload, to UDP port 53 on `192.168.0.101`.

**Important:** Port 53 is commonly used for DNS, but a destination host does not necessarily run a DNS service on that port. A packet test is not the same as a DNS query or a bandwidth-saturation test.

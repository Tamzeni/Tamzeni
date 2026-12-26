"""Builds monder.pcap: one real Ethernet / IPv4 / TCP / HTTP packet whose payload is a CV.

The hero image is drawn from these exact bytes, so the picture and the file always agree.
"""
import socket
import struct

# Name on the wire, label in the picture, value.
FIELDS = [
    ("Server", "Name", "Monder"),
    ("Mobile", "Mobile", "Swift, React Native"),
    ("Web", "Web", "TypeScript, React"),
    ("Backend", "Backend", "Go, Python, Django"),
    ("Scripts", "Automation", "Python, PowerShell"),
    ("Infra", "Infrastructure", "Azure, Linux, Docker"),
    ("Security", "Security", "Sentinel, Wazuh, Scapy"),
    ("Certs", "Certified", "CySA+, AZ-500"),
    ("Via", "Works at", "Revaluar"),
    ("Into", "Off the clock", "Cars, Ferrari first"),
]

# Sent after the IP packet ends, where most tools stop reading. No spoilers here.
TRAILER = bytes.fromhex("8504b605a74baa1fed4b8606a202af4bae0ef94ba10aa000b008a21fb70eb1")


def checksum(data):
    data += b"\0" * (len(data) % 2)
    total = sum(struct.unpack(f"!{len(data) // 2}H", data))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return ~total & 0xFFFF


def build():
    """Returns (packet, spans): spans are (label, value, first byte, end byte)."""
    # Documentation addresses (RFC 5737) and locally administered MACs: nobody's real network.
    src, dst = socket.inet_aton("192.0.2.1"), socket.inet_aton("198.51.100.7")
    ether = bytes.fromhex("020000000007" "020000000001" "0800")

    lines = [b"HTTP/1.1 200 OK\r\n"] + [f"{wire}: {value}\r\n".encode() for wire, _, value in FIELDS]
    payload = b"".join(lines) + b"Content-Length: 0\r\n\r\n"

    def tcp_header(check):
        return struct.pack("!HHIIBBHHH", 80, 50027, 1, 1, 5 << 4, 0x18, 65535, check, 0)

    size = 20 + len(payload)
    pseudo = src + dst + struct.pack("!BBH", 0, 6, size)
    tcp = tcp_header(checksum(pseudo + tcp_header(0) + payload))

    def ip_header(check):
        return struct.pack("!BBHHHBBH4s4s", 0x45, 0, 20 + size, 0x2026, 0x4000, 64, 6, check, src, dst)

    packet = ether + ip_header(checksum(ip_header(0))) + tcp + payload + TRAILER

    spans = [("Ethernet II", "", 0, 14), ("IPv4", "checksum valid", 14, 34), ("TCP", "port 80", 34, 54)]
    at = 54 + len(lines[0])
    for (_, label, value), line in zip(FIELDS, lines[1:]):
        spans.append((label, value, at, at + len(line) - 2))
        at += len(line)
    spans.append((f"Trailer, {len(TRAILER)} bytes", "not decoded", len(packet) - len(TRAILER), len(packet)))
    return packet, spans


def pcap(packet, when=1798243200):  # 2026-12-26 00:00 UTC
    head = struct.pack("<IHHiIII", 0xA1B2C3D4, 2, 4, 0, 0, 65535, 1)
    return head + struct.pack("<IIII", when, 0, len(packet), len(packet)) + packet

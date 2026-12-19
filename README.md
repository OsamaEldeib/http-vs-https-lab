# HTTP vs. HTTPS Packet Analysis Lab (Wireshark & Python)

## Summary
This project demonstrates the security risks of transmitting sensitive credentials over unencrypted **HTTP** and shows how **TLS (HTTPS)** encryption remediates the vulnerability. The lab captures plaintext login credentials on the loopback interface and contrasts them against encrypted traffic through the use of a local client-server environment built in Python and analyzed with **Wireshark**.

---

## Lab Architecture & Tools
* **OS & Capture Interface:** macOS (`Loopback: lo0`)
* **Web Servers:** Python 3 (`http.server` and `ssl` standard libraries)
* **Cryptography:** OpenSSL (locally generated self-signed certificate)
* **Packet Analysis:** Wireshark

### Repository Structure
```text
├── http_serv.py         # Vulnerable plain-text HTTP login server (Port 8080)
├── https_serv.py        # Remediated TLS-encrypted HTTPS login server (Port 8443)
├── images/              # Wireshark packet screenshots
└── README.md            # Project documentation and analysis
```

*(Note: `cert.pem` and `key.pem` are intentionally excluded from this repository because private keys should never be uploaded publicly.)*

---

## Phase 1: Demonstrating the Vulnerability (Plain-Text HTTP)

### 1. Setup & Execution
The unencrypted server (`http_serv.py`) listens on `http://127.0.0.1:8080` and serves a basic HTML login form that submits credentials via an HTTP `POST` request.

### 2. Wireshark Analysis
While capturing traffic on the loopback interface (`lo0`), the following display filter was used to isolate the login request:
```text
http.request.method == "POST"
```

Analyzing the packet using Wireshark's Follow > HTTP Stream feature displays the following details, with the login credentials shown in the red box:

![Plain-Text HTTP Credential Capture](images/http_plaintext_capture.png)

**Risk:** Anyone monitoring the same network (such as public Wi-Fi) could sniff this traffic and read the login credentials directly.

---

## Phase 2: Implementing the Fix (TLS / HTTPS)

### 1. Generating a Self-Signed Certificate
To encrypt traffic between the browser and the server, a private key (`key.pem`) and public certificate (`cert.pem`) were generated locally using OpenSSL:
```bash
openssl req -x509 -newkey rsa:2048 -keyout key.pem -out cert.pem -days 365 -nodes -subj "/CN=localhost"
```

* **Public Certificate (`cert.pem`):** Shared with the browser so it can encrypt the login data before sending it.
* **Private Key (`key.pem`):** Kept strictly on the server so only the server can decrypt and read the incoming data.

### 2. Verifying Encryption in Wireshark
After updating the server to use Python's `ssl` module on port `8443` (`https://127.0.0.1:8443`), the Wireshark display filter was changed to:
```text
tcp.port == 8443
```

Because the HTTP traffic is now wrapped inside TLS, Wireshark no longer displays the details in plain text. Right clicking the packet and using Follow > TCP Stream confirms that the HTTP traffic is wrapped in TLS encryption, displaying only unreadable ciphertext:

![Encrypted HTTPS Application Data Capture](images/https_encryption_capture.png)

---

## How to Run Locally
1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd http-vs-https-lab
   ```
2. **Run the HTTP test (Port 8080):**
   ```bash
   python3 http_serv.py
   ```
3. **Generate local certificates and run the HTTPS test (Port 8443):**
   ```bash
   openssl req -x509 -newkey rsa:2048 -keyout key.pem -out cert.pem -days 365 -nodes -subj "/CN=localhost"
   python3 https_serv.py
   ```

---

## Key Takeaways
* **Always Encrypt Login Traffic:** Any page handling passwords or sensitive data must use HTTPS (TLS) to prevent passive packet sniffing.
* **Self-Signed vs. Trusted Certificates:** Self-signed certificates encrypt traffic just like commercial ones, which is ideal for local testing, though public websites require certificates signed by a trusted Certificate Authority so browsers do not show security warnings.

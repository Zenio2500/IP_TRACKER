# IP TRACKER

**Precise ISP Locator for Public IPs**

**IP TRACKER** is a tool focused on identifying the exact location of the Internet Service Provider (ISP) that owns a public IP address. Unlike many geolocation APIs (such as IPAPI) that often return approximate coordinates, this application targets the actual provider's infrastructure.

## 🎯 Objective

To facilitate precise identification of the physical location of the internet provider linked to a public IP address, offering direct integration with Google Maps and Google Search to help users validate and correctly identify the address.

## ✨ Features

- **IP Query**: Simple interface for entering IPv4 addresses
- **ISP Identification**: Automatic extraction of provider name through the IPAPI API
- **Google Maps Visualization**: Button that redirects directly to the ISP location on Google Maps
- **Google Search**: In cases of multiple locations or ambiguity, allows searching for contextual information to determine the correct provider address

## 🛠️ Tech Stack

- **Python**: 3.7+
- **Framework**: [Flet](https://flet.dev/) - Python framework for creating multi-platform interfaces
- **External API**: [IPAPI](https://ipapi.co/) - IP geolocation service
- **Libraries**:
  - `flet` - Graphical interface
  - `requests` - HTTP requests
  - `urllib.parse` - URL encoding

## 📋 Requirements

- Python 3.7 or higher
- Internet connection
- Python dependencies (install via pip)

## 🚀 Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/Zenio2500/IP_TRACKER.git
cd IP_TRACKER
```

### 2. Install dependencies

```bash
pip install flet requests
```

### 3. Run the application

```bash
python IP_TRACKER.py
```

## 💡 How to Use

1. Enter a valid IPv4 address in the input field
2. Click the **RASTREAR** button
3. Wait for ISP and location identification
4. Use the buttons that appear:
   - **Localização**: Opens Google Maps with the ISP search
   - **Pesquisar no Google**: Opens a Google search for more information about the provider

## 📄 License

This project is under the MIT license. See the `LICENSE` file for more details.

# 🔐 IDS Monitor MTI - Intelligent Detection System

Advanced monitoring system for websites and network devices with real-time alerts

![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Production%20Ready-success)

## 📋 Table of Contents

- [Features](#-features)
- [Requirements](#-requirements)
- [Quick Installation](#-quick-installation)
- [Usage](#-usage)
- [Configuration](#-configuration)
- [Alerts](#-alerts)
- [FAQ](#-faq)

## ✨ Features

### 🌐 Website Monitoring
- ✅ Check website status (UP/DOWN/TIMEOUT)
- ⏱️ Response time measurement in milliseconds
- 🔒 SSL/TLS certificate validation with expiry warnings
- 🔄 Content change detection
- 📊 Uptime percentage tracking
- 🤖 AI-powered anomaly detection

### 🔌 Network Monitoring
- 📡 Real ping to network devices
- 📈 Bandwidth usage tracking
- 📊 Interactive pie chart visualization
- 🎯 Detailed statistics per device
- ⚡ Offline device detection
- 📉 Historical data analysis

### 🤖 Artificial Intelligence
- 📉 Statistical analysis of response times
- 🚨 Anomaly detection using Z-Score algorithm
- 💡 Smart recommendations for issues
- 📝 AI-powered threat reports

### 📧 Alert System
- ✉️ **Email Alerts** (Gmail, SMTP)
  - Beautiful HTML formatted messages
  - Gmail App Password support
  - Configurable SMTP servers
  - Alert cooldown to prevent spam

- 📱 **Telegram Alerts**
  - Instant notifications via Telegram Bot
  - Rich formatted messages with HTML
  - Easy setup with Bot Token

### 📊 User Interface
- 🎨 Modern dark theme GUI
- 📈 Real-time statistics dashboard
- 📊 Interactive bandwidth pie charts
- 📝 Live logging with color coding
- 💾 Export reports to HTML/TXT
- ⚙️ Easy configuration interface

## 🔧 Requirements

### System Requirements
- **Operating System**: Windows 10/11, Linux, macOS
- **Python**: Version 3.11.0 or higher
- **RAM**: 512 MB minimum
- **Storage**: 100 MB free space
- **Internet**: Required for monitoring and alerts

### Python Packages
All dependencies are listed in `requirements.txt`:
- `requests` - HTTP requests
- `matplotlib` - Chart visualization
- `psutil` - System information
- `tkinter` - GUI (usually included with Python)

## 🚀 Quick Installation

### Windows

1. **Download and Extract**
   ```
   Download the project and extract to: C:\IDS_Monitor
   ```

2. **Run Installation**
   ```
   Double-click: install.bat
   ```
   This will:
   - Check Python installation
   - Install all required packages
   - Create necessary directories

3. **Start Application**
   ```
   Double-click: run.bat
   ```

### Linux / macOS

1. **Clone or Download**
   ```bash
   cd ~/
   mkdir ids_monitor
   cd ids_monitor
   # Copy all files here
   ```

2. **Install Dependencies**
   ```bash
   pip3 install -r requirements.txt
   ```

3. **Run Application**
   ```bash
   python3 ids_monitor.py
   ```

## 📖 Usage

### First Time Setup

1. **Launch the Application**
   - Windows: Double-click `run.bat`
   - Linux/Mac: `python3 ids_monitor.py`

2. **Add Websites to Monitor**
   - Go to "Websites" tab
   - Enter URL (e.g., https://www.google.com)
   - Click "Add"
   - Repeat for all websites

3. **Add Network Devices**
   - Go to "Network & Bandwidth" tab
   - Enter IP address (e.g., 192.168.1.1)
   - Enter device name (e.g., Router)
   - Click "Add"
   - Repeat for all devices

4. **Configure Alerts** (Optional but Recommended)
   - Go to "Alert Settings" tab
   - Enable Email or Telegram alerts
   - Fill in configuration details
   - Click "Save All Settings"
   - Click "Test Alerts" to verify

5. **Start Monitoring**
   - Go to "Dashboard" tab
   - Click "Start Monitoring"
   - View real-time logs in "Logs" tab

### Dashboard Tab
- **Control Panel**: Start/Stop monitoring, Export reports, Test alerts
- **Statistics Cards**: Real-time monitoring stats
  - Total Sites / Sites Up / Sites Down
  - Total Devices / Devices Online
  - Alerts Sent

### Websites Tab
- Add/Remove websites to monitor
- View list of monitored websites
- Supports HTTP and HTTPS protocols

### Network & Bandwidth Tab
- **Left Panel**: Device management
  - Add/Remove network devices
  - View device list with IP and name
  
- **Right Panel**: Bandwidth visualization
  - Interactive pie chart
  - Shows bandwidth distribution
  - Displays ping times and uptime
  - Updates automatically during monitoring

### Alert Settings Tab
- **General Settings**
  - Check Interval (10-3600 seconds)
  - SSL Warning Days (1-90 days)

- **Email Configuration**
  - Enable/Disable email alerts
  - SMTP server settings
  - Authentication credentials
  - Recipient email

- **Telegram Configuration**
  - Enable/Disable Telegram alerts
  - Bot Token
  - Chat ID

### Logs Tab
- Real-time monitoring logs
- Color-coded messages:
  - 🟢 Green = Success
  - 🔴 Red = Error
  - 🟠 Orange = Warning
  - 🔵 Blue = Info
- Clear logs button
- Save logs to file

## ⚙️ Configuration

### Email Setup (Gmail Example)

1. **Enable 2-Step Verification**
   - Go to: https://myaccount.google.com/security
   - Enable "2-Step Verification"

2. **Generate App Password**
   - Go to: https://myaccount.google.com/apppasswords
   - Select "Mail" and "Windows Computer"
   - Copy the 16-character password

3. **Configure in IDS Monitor**
   ```
   SMTP Server: smtp.gmail.com
   SMTP Port: 587
   Your Email: your.email@gmail.com
   Email Password: [16-char App Password]
   Alert Recipient: alerts@example.com
   ```

### Telegram Setup

1. **Create Telegram Bot**
   - Open Telegram, search: @BotFather
   - Send: `/newbot`
   - Follow instructions
   - Copy Bot Token (looks like: 123456789:ABCdefGHIjklMNOpqrsTUVwxyz)

2. **Get Chat ID**
   - Send `/start` to your bot
   - Visit: `https://api.telegram.org/bot<YOUR_TOKEN>/getUpdates`
   - Find "chat":{"id": YOUR_CHAT_ID
   - Copy the Chat ID number

3. **Configure in IDS Monitor**
   ```
   Bot Token: 123456789:ABCdefGHIjklMNOpqrsTUVwxyz
   Chat ID: 123456789
   ```

### Custom SMTP Servers

The system supports any SMTP server:
- **Gmail**: smtp.gmail.com:587
- **Outlook**: smtp-mail.outlook.com:587
- **Yahoo**: smtp.mail.yahoo.com:587
- **Custom**: your.smtp.server:port

## 📧 Alerts

### Alert Types

1. **Website Alerts**
   - Site Down: Critical alert when website is unreachable
   - Timeout: When site doesn't respond within 10 seconds
   - SSL Expiring: Warning when certificate expires soon
   - Content Changed: Notification of content modifications
   - Response Anomaly: AI-detected unusual response times

2. **Network Alerts**
   - Device Offline: Critical alert when device doesn't respond
   - High Ping: Warning when ping exceeds thresholds
   - Bandwidth Issues: Notification of connectivity problems

### Alert Cooldown
- Prevents spam by limiting duplicate alerts
- Default cooldown: 5 minutes per alert type
- Configurable in code if needed

### Alert Severity Levels
- 🔴 **Critical**: Immediate action required (site down, device offline)
- 🟠 **High**: Important but not urgent (SSL expiring soon)
- 🟡 **Medium**: Monitor situation (response anomalies)

## 📊 Reports

### Export Functionality
- **HTML Reports**: Beautiful formatted reports with statistics
- **Text Logs**: Plain text log files
- **JSON Data**: Structured monitoring data

### Report Contents
- Monitoring statistics summary
- All system logs
- Timestamp information
- Device and website status

## 🔍 Monitoring Details

### Website Checks Include:
- HTTP status code
- Response time measurement
- SSL certificate validation
- Content hash comparison
- AI anomaly analysis
- Uptime calculation

### Network Checks Include:
- ICMP ping test
- Ping time measurement
- Packet loss detection
- Bandwidth estimation
- Device availability
- Historical tracking

## 🛠️ Troubleshooting

### Python Not Found
**Error**: "Python is not recognized"
**Solution**: 
- Install Python 3.11+ from python.org
- During installation, check "Add Python to PATH"

### Email Alerts Not Working
**Common Issues**:
1. Wrong App Password (not regular password)
2. 2-Step Verification not enabled
3. Firewall blocking port 587
4. Wrong SMTP server/port

**Test**: Use "Test Alerts" button to diagnose

### Telegram Alerts Not Working
**Common Issues**:
1. Wrong Bot Token format
2. Haven't sent `/start` to bot
3. Wrong Chat ID
4. Bot blocked or deleted

**Test**: Visit the getUpdates URL to verify

### GUI Not Appearing
**Solution**:
- Windows: Install latest Python with tkinter
- Linux: `sudo apt-get install python3-tk`
- macOS: Reinstall Python from python.org

### Network Devices Not Responding
**Checklist**:
1. Verify IP addresses are correct
2. Check firewall allows ICMP ping
3. Devices must be on same network
4. Some devices block ping by default

## 📁 File Structure

```
ids-monitor/
├── ids_monitor.py           # Main application code
├── requirements.txt         # Python dependencies
├── README.md               # This file
├── SETUP_GUIDE.md          # Detailed setup guide
├── TROUBLESHOOTING.md      # Problem solving guide
├── config_template.json    # Configuration template
├── install.bat             # Windows installer
├── run.bat                 # Windows launcher
└── ids_logs/               # Auto-created log directory
    └── monitoring_*.json   # Daily monitoring logs
```

## 🔒 Security Notes

### Credential Storage
- Configuration stored in `ids_config.json`
- Contains sensitive data (passwords, tokens)
- Keep this file secure
- Add to `.gitignore` if using Git
- Never share this file

### Best Practices
1. Use App Passwords instead of real passwords
2. Limit bot permissions in Telegram
3. Use dedicated email for alerts
4. Regular password rotation
5. Monitor log files for suspicious activity

## 🆘 Support

### Getting Help
1. Check TROUBLESHOOTING.md
2. Review SETUP_GUIDE.md
3. Check logs in Logs tab
4. Test individual components

### Common Questions

**Q: How often does it check websites?**
A: Configurable from 10 seconds to 1 hour (default: 60 seconds)

**Q: Can I monitor internal network devices?**
A: Yes, any device reachable by ping

**Q: Does it work on Raspberry Pi?**
A: Yes, runs on any system with Python 3.11+

**Q: Can I monitor HTTPS sites with self-signed certificates?**
A: Yes, but SSL validation will show warnings

**Q: How many sites/devices can I monitor?**
A: No hard limit, but recommend <50 for best performance

## 📝 License

MIT License - Free for personal and commercial use

## 👨‍💻 Project Information

- **Version**: 2.0 Production Ready
- **Python**: 3.11.0+
- **Status**: Stable and tested
- **Purpose**: MTI University Project 2026

## 🎯 Features Roadmap

### Current Version (2.0)
- ✅ Website monitoring
- ✅ Network device monitoring  
- ✅ Email alerts
- ✅ Telegram alerts
- ✅ AI anomaly detection
- ✅ Bandwidth tracking
- ✅ Interactive charts
- ✅ HTML reports

### Future Enhancements
- 🔄 Database integration
- 🔄 Web dashboard
- 🔄 Mobile app
- 🔄 Docker support
- 🔄 Multiple user accounts
- 🔄 Advanced scheduling

## 🙏 Credits

Developed for MTI University 2026
Built with Python, Tkinter, Matplotlib, and Requests

---

**Made with ❤️ for network monitoring and security**

For detailed setup instructions, see [SETUP_GUIDE.md](SETUP_GUIDE.md)
For troubleshooting help, see [TROUBLESHOOTING.md](TROUBLESHOOTING.md)
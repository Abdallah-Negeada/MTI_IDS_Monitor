# IDS Monitor MTI - Complete Setup Guide

## Table of Contents
1. [System Requirements](#system-requirements)
2. [Quick Installation](#quick-installation)
3. [Email Alert Setup](#email-alert-setup)
4. [Telegram Alert Setup](#telegram-alert-setup)
5. [Configuration Guide](#configuration-guide)
6. [First Run](#first-run)
7. [Usage Examples](#usage-examples)

---

## System Requirements

### Minimum Requirements
- **Operating System**: Windows 10/11, Linux, macOS
- **Python Version**: 3.11.0 or higher
- **RAM**: 2GB minimum (4GB recommended)
- **Disk Space**: 100MB free space
- **Network**: Internet connection for monitoring external sites

### Required Software
- Python 3.11+ (Download from [python.org](https://www.python.org/downloads/))
- pip (Python package installer - included with Python)
- tkinter (Usually included with Python)

---

## Quick Installation

### Windows Users

1. **Install Python** (if not already installed)
   - Download Python 3.11+ from python.org
   - **IMPORTANT**: Check "Add Python to PATH" during installation
   - Verify: Open CMD and type `python --version`

2. **Download the Project**
```bash
   # Extract the ids-monitor folder to your desired location
   cd ids-monitor
```

3. **Run the Easy Installer**
```bash
   # Double-click: install.bat
   # Or run in CMD:
   install.bat
```

4. **Launch the Application**
```bash
   # Double-click: run.bat
   # Or run in CMD:
   run.bat
```

### Linux/macOS Users

1. **Verify Python Installation**
```bash
   python3 --version  # Should be 3.11+
```

2. **Navigate to Project Directory**
```bash
   cd /path/to/ids-monitor
```

3. **Install Dependencies**
```bash
   pip3 install -r requirements.txt
```

4. **Make Scripts Executable** (Linux/macOS only)
```bash
   chmod +x *.sh
```

5. **Run the Application**
```bash
   python3 ids_monitor.py
```

---

## Email Alert Setup

### Gmail Configuration (Recommended)

1. **Enable 2-Step Verification**
   - Go to: [Google Account Security](https://myaccount.google.com/security)
   - Enable "2-Step Verification"

2. **Generate App Password**
   - Go to: [App Passwords](https://myaccount.google.com/apppasswords)
   - Select app: "Mail"
   - Select device: "Other" (enter "IDS Monitor")
   - Click "Generate"
   - **Copy the 16-character password** (e.g., `abcd efgh ijkl mnop`)

3. **Configure in IDS Monitor**
   - Open IDS Monitor
   - Go to "Alert Settings" tab
   - Check "Enable Email Alerts"
   - Fill in:
     - **SMTP Server**: `smtp.gmail.com`
     - **SMTP Port**: `587`
     - **Your Email**: `your.email@gmail.com`
     - **Email Password**: [Paste the 16-char app password]
     - **Alert Recipient Email**: `alerts@example.com` (can be same as your email)
   - Click "Save All Settings"
   - Click "Test Alerts" to verify

### Other Email Providers

#### Outlook/Hotmail
- **SMTP Server**: `smtp-mail.outlook.com`
- **SMTP Port**: `587`
- **Your Email**: `your.email@outlook.com`
- **Password**: Your account password
- Note: May require "Less secure app access" enabled

#### Yahoo Mail
- **SMTP Server**: `smtp.mail.yahoo.com`
- **SMTP Port**: `587`
- **Your Email**: `your.email@yahoo.com`
- **Password**: Use App Password (similar to Gmail)

#### Custom SMTP Server
- Contact your email provider for SMTP details
- Usually requires: server address, port (25/465/587), credentials

---

## Telegram Alert Setup

### Step 1: Create a Telegram Bot

1. **Open Telegram** (mobile or desktop app)

2. **Find BotFather**
   - Search for `@BotFather` in Telegram
   - Start a chat with BotFather

3. **Create New Bot**
   - Send command: `/newbot`
   - Follow the prompts:
     - Choose a name (e.g., "IDS Monitor Bot")
     - Choose a username (must end in 'bot', e.g., "ids_monitor_bot")
   
4. **Save the Bot Token**
   - BotFather will give you a token like:
```
     1234567890:ABCdefGHIjklMNOpqrsTUVwxyz
```
   - **SAVE THIS TOKEN** - you'll need it!

### Step 2: Get Your Chat ID

1. **Start Your Bot**
   - Find your bot in Telegram (use the username you created)
   - Click "Start" or send `/start` to your bot

2. **Get Your Chat ID**
   - Open this URL in your browser (replace YOUR_BOT_TOKEN):
```
     https://api.telegram.org/botYOUR_BOT_TOKEN/getUpdates
```
   - Example:
```
     https://api.telegram.org/bot1234567890:ABCdefGHIjklMNOpqrsTUVwxyz/getUpdates
```
   
3. **Find the Chat ID**
   - Look for `"chat":{"id":123456789`
   - Your chat ID is the number (e.g., `123456789`)
   - It might be negative for groups (e.g., `-987654321`)

### Step 3: Configure in IDS Monitor

1. Open IDS Monitor application
2. Go to "Alert Settings" tab
3. Check "Enable Telegram Alerts"
4. Enter:
   - **Bot Token**: `1234567890:ABCdefGHIjklMNOpqrsTUVwxyz`
   - **Chat ID**: `123456789`
5. Click "Save All Settings"
6. Click "Test Alerts" to verify

### Telegram Group Alerts (Optional)

To send alerts to a Telegram group:

1. Create a Telegram group
2. Add your bot to the group (as admin)
3. Send a message in the group
4. Use the getUpdates URL to find the **negative** chat ID
5. Use that negative ID in IDS Monitor configuration

---

## Configuration Guide

### Manual Configuration (config_template.json)

If you need to manually edit configuration:
```json
{
  "sites": [
    "https://www.google.com",
    "https://www.github.com"
  ],
  "network_devices": [
    {
      "ip": "192.168.1.1",
      "name": "Main Router"
    },
    {
      "ip": "8.8.8.8",
      "name": "Google DNS"
    }
  ],
  "check_interval": 60,
  "ssl_warning_days": 30,
  "email_alerts": true,
  "smtp_server": "smtp.gmail.com",
  "smtp_port": 587,
  "smtp_user": "your.email@gmail.com",
  "smtp_password": "your_app_password_here",
  "alert_email": "alerts@example.com",
  "telegram_alerts": true,
  "telegram_bot_token": "1234567890:ABCdefGHIjklMNOpqrsTUVwxyz",
  "telegram_chat_id": "123456789"
}
```

Save this as `ids_config.json` in the same folder as `ids_monitor.py`

---

## First Run

### Initial Setup Checklist

1. **Launch Application**
```bash
   run.bat  # Windows
   python3 ids_monitor.py  # Linux/macOS
```

2. **Add Websites to Monitor**
   - Go to "Websites" tab
   - Enter URL (e.g., `https://www.example.com`)
   - Click "Add"
   - Repeat for all sites you want to monitor

3. **Add Network Devices**
   - Go to "Network & Bandwidth" tab
   - Enter IP address (e.g., `192.168.1.1`)
   - Enter device name (e.g., "Router")
   - Click "Add"
   - Repeat for all devices

4. **Configure Alerts** (Optional but recommended)
   - Go to "Alert Settings" tab
   - Set up Email and/or Telegram (see sections above)
   - Click "Save All Settings"
   - Click "Test Alerts" to verify

5. **Start Monitoring**
   - Go to "Dashboard" tab
   - Click "Start Monitoring"
   - Watch the logs in real-time

---

## Usage Examples

### Example 1: Monitor Your Website

1. Add website: `https://www.yourwebsite.com`
2. Set check interval: 60 seconds
3. Enable email alerts
4. Start monitoring
5. You'll receive alerts if:
   - Site goes down
   - SSL certificate expires soon
   - Response time is unusually high
   - Content changes detected

### Example 2: Monitor Home Network

1. Add devices:
   - Router: `192.168.1.1`
   - NAS Server: `192.168.1.100`
   - Smart TV: `192.168.1.150`
2. Set check interval: 30 seconds
3. Enable Telegram alerts for instant notifications
4. Start monitoring
5. View bandwidth distribution in pie chart

### Example 3: Business Server Monitoring

1. Add critical servers:
   - Web Server: `https://api.yourcompany.com`
   - Database Server IP: `10.0.0.5`
   - Load Balancer IP: `10.0.0.10`
2. Set check interval: 30 seconds
3. Enable both Email + Telegram alerts
4. Set SSL warning: 14 days
5. Export reports daily for compliance

---

## Advanced Configuration

### Custom Check Intervals

- **High-frequency monitoring**: 10-30 seconds (for critical systems)
- **Standard monitoring**: 60 seconds (recommended)
- **Low-frequency monitoring**: 300-600 seconds (for less critical systems)

### SSL Certificate Monitoring

- Set warning days (1-90)
- Recommended: 30 days for standard, 14 days for critical
- Alerts trigger at specified threshold

### Bandwidth Tracking

- Real-time ping monitoring
- Bandwidth estimation based on response times
- Historical data visualization
- Uptime percentage tracking

---

## Security Best Practices

1. **Protect Configuration Files**
   - Never share `ids_config.json` (contains passwords)
   - Add to `.gitignore` if using version control

2. **Use App Passwords**
   - Never use your main email password
   - Use Gmail App Passwords or equivalent

3. **Secure Telegram Bot**
   - Keep bot token private
   - Only share with trusted users
   - Revoke token if compromised (via BotFather)

4. **Regular Backups**
   - Export logs regularly
   - Keep configuration backups
   - Document your setup

---

## Getting Help

### Common Issues
- Check `TROUBLESHOOTING.md` for solutions
- Enable detailed logging in the Logs tab
- Test alerts individually to identify issues

### Contact Support
- Report issues on GitHub
- Include error messages and logs
- Specify your OS and Python version

---

## Next Steps

1. Complete the setup following this guide
2. Start monitoring your first website/device
3. Test alert notifications
4. Customize check intervals
5. Review logs regularly
6. Export reports for analysis

**Your IDS Monitor is now ready for production use!**
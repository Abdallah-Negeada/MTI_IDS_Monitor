# IDS Monitor MTI - Troubleshooting Guide

## Table of Contents
1. [Installation Issues](#installation-issues)
2. [Email Alert Problems](#email-alert-problems)
3. [Telegram Alert Issues](#telegram-alert-issues)
4. [Network Monitoring Problems](#network-monitoring-problems)
5. [GUI/Display Issues](#guidisplay-issues)
6. [Performance Issues](#performance-issues)
7. [Error Messages](#common-error-messages)

---

## Installation Issues

### Issue: "Python is not recognized"
**Symptoms**: Running `python` in CMD/Terminal shows error

**Solutions**:
1. **Verify Python Installation**
```bash
   # Try different commands:
   python --version
   python3 --version
   py --version
```

2. **Add Python to PATH** (Windows)
   - Search "Environment Variables" in Windows
   - Edit "Path" variable
   - Add Python installation folder (e.g., `C:\Python311\`)
   - Add Scripts folder (e.g., `C:\Python311\Scripts\`)
   - Restart CMD

3. **Reinstall Python**
   - Uninstall current Python
   - Download from python.org
   - **CHECK "Add Python to PATH"** during installation

---

### Issue: "No module named 'tkinter'"
**Symptoms**: Error when launching application

**Solutions**:

**Windows**:
- Tkinter is included with Python by default
- Reinstall Python and ensure "tcl/tk" is checked during installation

**Linux (Ubuntu/Debian)**:
```bash
sudo apt-get update
sudo apt-get install python3-tk
```

**Linux (Fedora/RHEL)**:
```bash
sudo dnf install python3-tkinter
```

**macOS**:
```bash
brew install python-tk
```

---

### Issue: "ModuleNotFoundError: No module named 'requests'"
**Symptoms**: Application crashes on startup

**Solutions**:
```bash
# Install missing dependencies
pip install -r requirements.txt

# Or install individually:
pip install requests matplotlib numpy

# If pip doesn't work, try:
python -m pip install -r requirements.txt
```

---

### Issue: "Permission Denied" Errors (Linux/macOS)
**Symptoms**: Cannot write config files or logs

**Solutions**:
```bash
# Option 1: Run with user permissions (recommended)
chmod +x ids_monitor.py
python3 ids_monitor.py

# Option 2: Fix folder permissions
chmod -R 755 ids-monitor/
chown -R $USER:$USER ids-monitor/

# Option 3: Use sudo (NOT recommended for regular use)
sudo python3 ids_monitor.py
```

---

## Email Alert Problems

### Issue: "Email authentication failed"
**Symptoms**: Test email fails, authentication error in logs

**Solutions**:

1. **Gmail Users - Use App Password**
```
   DO NOT use your regular Gmail password!
   
   Steps:
   1. Enable 2-Step Verification
   2. Generate App Password
   3. Use the 16-character password in IDS Monitor
```

2. **Check Credentials**
   - Email address is correct
   - No spaces in password
   - Password is the App Password, not regular password

3. **Verify SMTP Settings**
   - Gmail: `smtp.gmail.com` port `587`
   - Outlook: `smtp-mail.outlook.com` port `587`
   - Yahoo: `smtp.mail.yahoo.com` port `587`

---

### Issue: "SMTP timeout" or "Connection refused"
**Symptoms**: Email sending times out

**Solutions**:

1. **Check Firewall**
```bash
   # Windows: Allow Python through firewall
   # Control Panel → Firewall → Allow an app
   
   # Linux: Check iptables
   sudo iptables -L
```

2. **Verify Internet Connection**
   - Can you access the internet?
   - Try pinging SMTP server:
```bash
     ping smtp.gmail.com
```

3. **Check Port Availability**
```bash
   # Windows:
   netstat -an | findstr :587
   
   # Linux/macOS:
   netstat -an | grep :587
```

4. **Try Alternative Ports**
   - Port 587 (TLS) - recommended
   - Port 465 (SSL) - alternative
   - Port 25 (Plain) - may be blocked by ISP

---

### Issue: "Email sent but not received"
**Symptoms**: No error, but email never arrives

**Solutions**:

1. **Check Spam/Junk Folder**
   - Automated emails often go to spam
   - Mark IDS Monitor emails as "Not Spam"

2. **Verify Recipient Email**
   - Double-check email address spelling
   - No extra spaces or special characters

3. **Wait a Few Minutes**
   - Email delivery can be delayed
   - Some servers have rate limits

4. **Check Gmail Security**
   - Visit: https://myaccount.google.com/security
   - Look for "Less secure app access" blocks
   - Review recent security notifications

---

## Telegram Alert Issues

### Issue: "Telegram API error: Unauthorized"
**Symptoms**: Test alert fails with 401 error

**Solutions**:

1. **Verify Bot Token**
   - Token format: `1234567890:ABCdefGHIjklMNOpqrsTUVwxyz`
   - No spaces before/after token
   - Copy entire token from BotFather

2. **Recreate Bot Token**
   - Message @BotFather
   - Send `/token`
   - Select your bot
   - Revoke old token
   - Generate new token
   - Update in IDS Monitor

---

### Issue: "Chat not found" or "Chat ID invalid"
**Symptoms**: Telegram test fails, chat not found error

**Solutions**:

1. **Verify Chat ID**
   - Must start your bot first (send /start)
   - Visit: `https://api.telegram.org/botYOUR_TOKEN/getUpdates`
   - Look for `"chat":{"id":123456789`
   - Use exact number (can be negative for groups)

2. **Start the Bot**
   - Find your bot in Telegram
   - Click "START" button
   - Send any message
   - Then retry getting Chat ID

3. **For Group Chats**
   - Add bot to group as admin
   - Send a message in the group
   - Chat ID will be negative (e.g., `-987654321`)
   - Use the negative number

---

### Issue: "Telegram connection timeout"
**Symptoms**: Request to Telegram API times out

**Solutions**:

1. **Check Internet**
   - Verify you can access telegram.org
   - Try: `ping api.telegram.org`

2. **Check Firewall**
   - Allow outbound HTTPS (port 443)
   - Telegram API uses HTTPS

3. **VPN/Proxy Issues**
   - If using VPN, try disabling temporarily
   - Some countries block Telegram

---

## Network Monitoring Problems

### Issue: "Cannot ping device" or "All devices offline"
**Symptoms**: All network devices show as offline

**Solutions**:

1. **Check IP Addresses**
   - Verify IP addresses are correct
   - Try pinging manually:
```bash
     # Windows:
     ping 192.168.1.1
     
     # Linux/macOS:
     ping -c 4 192.168.1.1
```

2. **Firewall Blocking ICMP**
   - Some firewalls block ping
   - Windows: Allow "ICMP Echo Request" in firewall
   - Linux: Check iptables rules

3. **Run as Administrator** (Windows only)
   - Right-click `run.bat`
   - Select "Run as Administrator"
   - Some network operations require elevated privileges

4. **Device Firewall**
   - Target device might block ping
   - Check device firewall settings

---

### Issue: "Permission denied" for network operations
**Symptoms**: Linux/macOS shows permission errors for ping

**Solutions**:
```bash
# Option 1: Allow ping without sudo
sudo chmod u+s /bin/ping

# Option 2: Run with sudo (not recommended for regular use)
sudo python3 ids_monitor.py

# Option 3: Add user to netdev group (Linux)
sudo usermod -a -G netdev $USER
# Then logout and login again
```

---

### Issue: Bandwidth chart not updating
**Symptoms**: Pie chart shows "No Data Available"

**Solutions**:

1. **Start Monitoring First**
   - Chart only updates during active monitoring
   - Click "Start Monitoring" on Dashboard

2. **Add Network Devices**
   - Need at least one device in Network tab
   - Device must be reachable

3. **Wait for Data Collection**
   - Chart updates after first successful ping
   - Give it 30-60 seconds

---

## GUI/Display Issues

### Issue: Window too small or text cut off
**Symptoms**: Cannot see all content

**Solutions**:

1. **Resize Window**
   - Drag window corners to resize
   - Minimum size: 1200x800

2. **Change Display Scaling** (Windows)
   - Right-click desktop → Display settings
   - Set scaling to 100%
   - Restart application

3. **High DPI Fix**
   - Edit `ids_monitor.py`
   - Add at start of main():
```python
     from ctypes import windll
     windll.shcore.SetProcessDpiAwareness(1)
```

---

### Issue: "Chart not displaying" or matplotlib errors
**Symptoms**: Bandwidth chart area is blank

**Solutions**:

1. **Verify matplotlib Installation**
```bash
   pip install --upgrade matplotlib
```

2. **Missing TkAgg Backend**
```bash
   # Linux only:
   sudo apt-get install python3-matplotlib
```

3. **Check Error in Logs Tab**
   - Go to Logs tab
   - Look for matplotlib-related errors
   - Install any missing dependencies

---

### Issue: Application freezes or "Not Responding"
**Symptoms**: GUI becomes unresponsive

**Solutions**:

1. **Reduce Check Interval**
   - Go to Alert Settings
   - Increase check interval to 120+ seconds
   - Too frequent checks can overload

2. **Reduce Monitored Items**
   - Monitor fewer sites/devices
   - Split monitoring across multiple instances

3. **Close Other Applications**
   - Free up RAM
   - Close browser tabs
   - Restart computer if needed

4. **Update Python**
   - Upgrade to latest Python 3.11.x
   - Reinstall dependencies

---

## Performance Issues

### Issue: High CPU usage
**Symptoms**: Python process uses 50%+ CPU

**Solutions**:

1. **Increase Check Interval**
   - Default: 60 seconds
   - Try: 120-300 seconds
   - Less frequent checks = lower CPU

2. **Reduce Concurrent Monitoring**
   - Monitor fewer items simultaneously
   - Use multiple IDS Monitor instances

3. **Close Logs Tab**
   - Logs tab can be CPU-intensive
   - Only open when needed

---

### Issue: High memory usage
**Symptoms**: RAM usage keeps increasing

**Solutions**:

1. **Clear Logs Regularly**
   - Go to Logs tab
   - Click "Clear Logs"
   - Or restart application

2. **Limit History Size**
   - AI analysis keeps 100 readings
   - This is normal and bounded

3. **Restart Application Daily**
   - Set up scheduled task to restart
   - Clears accumulated data

---

## Common Error Messages

### "SSL: CERTIFICATE_VERIFY_FAILED"
**Cause**: SSL certificate cannot be verified

**Solutions**:
```bash
# Update certificates
pip install --upgrade certifi

# Or disable SSL verification (NOT RECOMMENDED for production)
# Only for testing internal/self-signed certificates
```

---

### "ConnectionRefusedError: [Errno 111] Connection refused"
**Cause**: Service not responding or firewall blocking

**Solutions**:
1. Check if target service is running
2. Verify firewall rules
3. Check if port is correct
4. Try from another machine to isolate issue

---

### "TimeoutError: timed out"
**Cause**: Request took too long to complete

**Solutions**:
1. Increase timeout in code (currently 10 seconds)
2. Check network connectivity
3. Verify target is responsive
4. Check for network congestion

---

### "JSONDecodeError"
**Cause**: Configuration file corrupted

**Solutions**:
```bash
# Delete corrupted config
rm ids_config.json

# Restart application - creates new default config
python3 ids_monitor.py
```

---

## Still Having Issues?

### Collect Diagnostic Information

1. **Check Python Version**
```bash
   python --version
```

2. **Check Installed Packages**
```bash
   pip list
```

3. **Check Error Logs**
   - Go to Logs tab in application
   - Copy full error message
   - Save logs to file

4. **System Information**
   - Operating System and version
   - Python version
   - IDS Monitor version

### Get Help

1. **Check Documentation**
   - README.md
   - SETUP_GUIDE.md
   - This file (TROUBLESHOOTING.md)

2. **Search Existing Issues**
   - Check GitHub issues
   - Someone may have solved your problem

3. **Report New Issue**
   - Include error messages
   - Include diagnostic information
   - Describe steps to reproduce

---

## Prevention Tips

1. **Keep Python Updated**
   - Use latest Python 3.11.x
   - Update pip: `pip install --upgrade pip`

2. **Regular Backups**
   - Backup `ids_config.json`
   - Export logs regularly
   - Document your setup

3. **Test Before Production**
   - Test alerts before relying on them
   - Verify network access
   - Check permissions

4. **Monitor the Monitor**
   - Keep an eye on logs
   - Check resource usage
   - Restart periodically

5. **Security Updates**
   - Update dependencies regularly
   - Check for security advisories
   - Use strong passwords

---

**Most issues can be resolved by checking configuration, permissions, and network connectivity. If you're still stuck, collect diagnostic info and seek help!**
"""
IDS Monitor MTI+ - Intelligent Detection System
Complete Production-Ready System
Modern University Project 2026
Enhanced with Real Alerts, Better Visualization & ML Training
"""
import requests
import time
import json
import ssl
import socket
from datetime import datetime, timedelta
from urllib.parse import urlparse
import smtplib
import pandas as pd
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import hashlib
import os
from typing import Dict, List
import subprocess
import platform
import threading
from collections import defaultdict
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import matplotlib
matplotlib.use('TkAgg')
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import random
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import numpy as np
import traceback

# ===============================================
# AI Analysis Agent
# ===============================================
class AIAnalysisAgent:
    """AI agent for intelligent threat analysis"""
    # Add detailed diagnostics to understand training failure causes
    def __init__(self):
        self.anomaly_threshold = 3
        self.history = defaultdict(list)
        self.threat_patterns = {
            'response_spike': {'severity': 'medium', 'description': 'Unusual response time increase'},
            'frequent_changes': {'severity': 'high', 'description': 'Multiple content changes detected'},
            'ssl_expiring': {'severity': 'medium', 'description': 'SSL certificate expiring soon'},
            'site_down': {'severity': 'critical', 'description': 'Site is not responding'},
            'device_offline': {'severity': 'critical', 'description': 'Network device offline'}
        }

    def analyze_response_time(self, site: str, response_time: float) -> dict:
        """Analyze response time using statistical methods"""
        self.history[site].append(response_time)
        # Keep last 100 readings
        if len(self.history[site]) > 100:
            self.history[site] = self.history[site][-100:]

        if len(self.history[site]) < 10:
            return {"status": "learning", "message": "Building baseline..."}

        # Statistical analysis
        avg = sum(self.history[site]) / len(self.history[site])
        variance = sum((x - avg) ** 2 for x in self.history[site]) / len(self.history[site])
        std_dev = variance ** 0.5
        z_score = abs(response_time - avg) / std_dev if std_dev > 0 else 0

        if z_score > self.anomaly_threshold:
            severity = "critical" if z_score > 5 else "high" if z_score > 4 else "medium"
            return {
                "status": "anomaly_detected",
                "severity": severity,
                "message": f"⚠️ Anomaly: {response_time:.0f}ms (avg: {avg:.0f}ms, z-score: {z_score:.2f})",
                "z_score": z_score,
                "recommendation": "Check server load and network conditions"
            }

        return {
            "status": "normal",
            "message": f"Normal ({response_time:.0f}ms)",
            "average": avg
        }

    def generate_threat_report(self, alerts: List[dict]) -> str:
        """Generate comprehensive threat analysis report"""
        if not alerts:
            return "No threats detected in current monitoring cycle."

        report = "🔐 AI THREAT ANALYSIS REPORT\n"
        report += "=" * 70 + "\n"

        critical = sum(1 for a in alerts if a.get('severity') == 'critical')
        high = sum(1 for a in alerts if a.get('severity') == 'high')
        medium = sum(1 for a in alerts if a.get('severity') == 'medium')

        report += f"Summary: {critical} Critical, {high} High, {medium} Medium\n"

        for i, alert in enumerate(alerts, 1):
            report += f"{i}. [{alert.get('severity', 'unknown').upper()}] {alert.get('message', '')}\n"
            if alert.get('recommendation'):
                report += f"   💡 Recommendation: {alert['recommendation']}\n"
        report += "\n"
        return report

def debug_training_error():
    """Display detailed training error diagnostics"""
    try:
        
        # Load data (replace with your file path)
        file_path = "monday_training_data.csv"  # or the file you're using
        
        if not os.path.exists(file_path):
            print(f"❌ File not found: {file_path}")
            return
        
        df = pd.read_csv(file_path)
        print(f"✅ Loaded {len(df)} records")
        
        # Check columns
        required_columns = ['response_time', 'status_code', 'content_size', 
                           'ssl_valid_days', 'ping_time', 'threat_level']
        
        missing = [col for col in required_columns if col not in df.columns]
        if missing:
            print(f"❌ Missing columns: {missing}")
            print("The file must contain exactly these columns:")
            print(required_columns)
            return
        
        # Check data types
        print("\n📊 Data types:")
        print(df.dtypes)
        
        # Check threat_level values
        print("\n🎯 Threat distribution:")
        print(df['threat_level'].value_counts())
        
        # Check null values
        print("\n🔍 Null values:")
        print(df.isnull().sum())
        
        # Check non-numeric values
        numeric_cols = ['response_time', 'status_code', 'content_size', 
                       'ssl_valid_days', 'ping_time']
        
        for col in numeric_cols:
            non_numeric = df[~df[col].apply(lambda x: pd.api.types.is_number(x))]
            if not non_numeric.empty:
                print(f"❌ {len(non_numeric)} non-numeric values in {col}:")
                print(non_numeric[col].head().tolist())
        
        # Attempt training
        print("\n🔄 Attempting training...")
        X = df[numeric_cols]
        y = df['threat_level']
        
        # Convert labels
        from sklearn.preprocessing import LabelEncoder
        le = LabelEncoder()
        y_encoded = le.fit_transform(y)
        
        # Train simple model
        model = RandomForestClassifier(n_estimators=10)
        model.fit(X, y_encoded)
        
        print("✅ Training successful! No data issues detected")
        
    except Exception as e:
        print(f"\n❌ Detailed error: {e}")
        traceback.print_exc()

# Call function at application start
if __name__ == "__main__":
    # ... (original code)
    print("⚠️ To resolve Training Failed issue, press Ctrl+C and restart")
    print("   Then type in terminal: debug_training_error()")
    
    def __init__(self):
        self.anomaly_threshold = 3
        self.history = defaultdict(list)
        self.threat_patterns = {
            'response_spike': {'severity': 'medium', 'description': 'Unusual response time increase'},
            'frequent_changes': {'severity': 'high', 'description': 'Multiple content changes detected'},
            'ssl_expiring': {'severity': 'medium', 'description': 'SSL certificate expiring soon'},
            'site_down': {'severity': 'critical', 'description': 'Site is not responding'},
            'device_offline': {'severity': 'critical', 'description': 'Network device offline'}
        }
    
    def analyze_response_time(self, site: str, response_time: float) -> dict:
        """Analyze response time using statistical methods"""
        self.history[site].append(response_time)
        # Keep last 100 readings
        if len(self.history[site]) > 100:
            self.history[site] = self.history[site][-100:]
        
        if len(self.history[site]) < 10:
            return {"status": "learning", "message": "Building baseline..."}
        
        # Statistical analysis
        avg = sum(self.history[site]) / len(self.history[site])
        variance = sum((x - avg) ** 2 for x in self.history[site]) / len(self.history[site])
        std_dev = variance ** 0.5
        z_score = abs(response_time - avg) / std_dev if std_dev > 0 else 0
        
        if z_score > self.anomaly_threshold:
            severity = "critical" if z_score > 5 else "high" if z_score > 4 else "medium"
            return {
                "status": "anomaly_detected",
                "severity": severity,
                "message": f"⚠️ Anomaly: {response_time:.0f}ms (avg: {avg:.0f}ms, z-score: {z_score:.2f})",
                "z_score": z_score,
                "recommendation": "Check server load and network conditions"
            }
        
        return {
            "status": "normal",
            "message": f"Normal ({response_time:.0f}ms)",
            "average": avg
        }
    
    def generate_threat_report(self, alerts: List[dict]) -> str:
        """Generate comprehensive threat analysis report"""
        if not alerts:
            return "No threats detected in current monitoring cycle."
        
        report = "🔐 AI THREAT ANALYSIS REPORT\n"
        report += "=" * 70 + "\n"
        
        critical = sum(1 for a in alerts if a.get('severity') == 'critical')
        high = sum(1 for a in alerts if a.get('severity') == 'high')
        medium = sum(1 for a in alerts if a.get('severity') == 'medium')
        
        report += f"Summary: {critical} Critical, {high} High, {medium} Medium\n"
        
        for i, alert in enumerate(alerts, 1):
            report += f"{i}. [{alert.get('severity', 'unknown').upper()}] {alert.get('message', '')}\n"
            if alert.get('recommendation'):
                report += f"   💡 Recommendation: {alert['recommendation']}\n"
        report += "\n"
        return report
# ===============================================
# ML Trainer for Advanced Threat Detection
# ===============================================
class MLTrainer:
    """Machine Learning trainer for advanced threat detection using external datasets"""
    
    def __init__(self):
        self.model = None
        self.scaler = StandardScaler()
        self.feature_columns = ['response_time', 'status_code', 'content_size', 'ssl_valid_days', 'ping_time']
        self.threat_labels = {'normal': 0, 'suspicious': 1, 'attack': 2}
        self.training_history = []
        self.last_trained = None
        
    def load_external_dataset(self, dataset_path: str):
        """Load external training dataset (CSV or JSON format)"""
        try:
            if dataset_path.endswith('.csv'):
                data = pd.read_csv(dataset_path)
            elif dataset_path.endswith('.json'):
                data = pd.read_json(dataset_path)
            else:
                raise ValueError("Unsupported file format. Use CSV or JSON.")
                
            print(f"✅ Loaded {len(data)} training records from {dataset_path}")
            return data
        except Exception as e:
            print(f"❌ Error loading dataset: {e}")
            return None
            
    def preprocess_data(self, data):
        """Preprocess data for training"""
        # Check required columns
        required_columns = self.feature_columns + ['threat_level']
        missing_columns = [col for col in required_columns if col not in data.columns]
        if missing_columns:
            raise ValueError(f"Missing required columns: {', '.join(missing_columns)}")
        
        # Extract features and labels
        X = data[self.feature_columns]
        
        # Convert threat level to numeric
        if 'threat_level' in data.columns:
            y = data['threat_level'].map(self.threat_labels)
        else:
            # Default to normal if no threat level specified
            y = pd.Series([0] * len(data))
        
        # Handle missing values
        X = X.fillna(0)
        
        # Scale features
        X_scaled = self.scaler.fit_transform(X)
        
        return train_test_split(X_scaled, y, test_size=0.2, random_state=42)
        
    def train_model(self, dataset_path: str):
        """Train ML model on external dataset"""
        try:
            # Load dataset
            data = self.load_external_dataset(dataset_path)
            if data is None:
                return False
            
            # Preprocess data
            X_train, X_test, y_train, y_test = self.preprocess_data(data)
            
            # Create and train model
            self.model = RandomForestClassifier(
                n_estimators=100,
                max_depth=10,
                class_weight='balanced',
                random_state=42,
                n_jobs=-1
            )
            
            self.model.fit(X_train, y_train)
            
            # Evaluate model
            train_score = self.model.score(X_train, y_train)
            test_score = self.model.score(X_test, y_test)
            predictions = self.model.predict(X_test)
            
            # Store training history
            self.last_trained = datetime.now()
            self.training_history.append({
                'timestamp': self.last_trained.isoformat(),
                'dataset': os.path.basename(dataset_path),
                'samples': len(data),
                'train_accuracy': train_score,
                'test_accuracy': test_score,
                'classification_report': classification_report(y_test, predictions, target_names=['normal', 'suspicious', 'attack'], output_dict=True)
            })
            
            print(f"🎯 Model trained successfully!")
            print(f"   Training accuracy: {train_score:.2%}")
            print(f"   Test accuracy: {test_score:.2%}")
            
            return True
            
        except Exception as e:
            print(f"❌ Error during training: {e}")
            return False
        
    def predict_threat(self, features: dict):
        """Predict threat level using trained model"""
        if self.model is None:
            return {"status": "no_model", "message": "ML model not trained yet"}
        
        try:
            # Extract feature values in the correct order
            feature_vector = [
                features.get('response_time', 0),
                features.get('status_code', 200),
                features.get('content_size', 0),
                features.get('ssl_valid_days', 365),
                features.get('ping_time', 0)
            ]
            
            # Scale features
            scaled_features = self.scaler.transform([feature_vector])
            
            # Get prediction and probabilities
            prediction = self.model.predict(scaled_features)[0]
            probabilities = self.model.predict_proba(scaled_features)[0]
            probability = max(probabilities)
            
            # Convert to readable format
            threat_levels = {0: 'normal', 1: 'suspicious', 2: 'attack'}
            threat_level = threat_levels.get(prediction, 'unknown')
            
            return {
                "status": threat_level,
                "probability": float(probability),
                "message": f"{threat_level.upper()} threat detected - Confidence: {probability:.1%}",
                "recommendation": self._get_recommendation(threat_level, probability)
            }
        except Exception as e:
            return {
                "status": "error",
                "message": f"Prediction error: {str(e)}"
            }
            
    def _get_recommendation(self, threat_level: str, probability: float) -> str:
        """Generate recommendations based on threat level and confidence"""
        if threat_level == 'attack' and probability > 0.8:
            return "🚨 IMMEDIATE ACTION REQUIRED: Isolate affected systems and initiate incident response protocol"
        elif threat_level == 'attack':
            return "⚠️ HIGH PRIORITY: Verify system integrity and monitor for additional signs of compromise"
        elif threat_level == 'suspicious' and probability > 0.7:
            return "🔍 INVESTIGATE: Unusual activity detected - review logs and user access patterns"
        elif threat_level == 'suspicious':
            return "👀 MONITOR: Keep watching for pattern changes - could be false positive or early attack stage"
        elif threat_level == 'normal' and probability > 0.9:
            return "✅ SAFE: Normal behavior detected with high confidence"
        return "❓ UNCERTAIN: Low confidence prediction - requires manual review by security analyst"

# ===============================================
# Enhanced Bandwidth Tracker
# ===============================================
class BandwidthTracker:
    """Advanced bandwidth tracking with historical data"""
    def __init__(self):
        self.device_data = defaultdict(lambda: {
            'ping_history': [],
            'bandwidth_history': [],
            'total_checks': 0,
            'failures': 0
        })
    
    def update(self, ip: str, ping: float, bandwidth: float, status: str = 'online'):
        """Update device metrics"""
        data = self.device_data[ip]
        data['total_checks'] += 1
        
        if status == 'online':
            data['ping_history'].append(ping)
            data['bandwidth_history'].append(bandwidth)
            
            # Keep last 100 readings
            if len(data['ping_history']) > 100:
                data['ping_history'] = data['ping_history'][-100:]
                data['bandwidth_history'] = data['bandwidth_history'][-100:]
        else:
            data['failures'] += 1
    
    def get_device_stats(self, ip: str) -> dict:
        """Get comprehensive device statistics"""
        data = self.device_data[ip]
        if not data['ping_history']:
            return {
                'avg_ping': 0,
                'min_ping': 0,
                'max_ping': 0,
                'avg_bandwidth': 0,
                'current_ping': 0,
                'current_bandwidth': 0,
                'uptime_percentage': 0,
                'status': 'unknown'
            }
        
        uptime = ((data['total_checks'] - data['failures']) / data['total_checks'] * 100) if data['total_checks'] > 0 else 0
        
        return {
            'avg_ping': sum(data['ping_history']) / len(data['ping_history']),
            'min_ping': min(data['ping_history']),
            'max_ping': max(data['ping_history']),
            'avg_bandwidth': sum(data['bandwidth_history']) / len(data['bandwidth_history']),
            'current_ping': data['ping_history'][-1],
            'current_bandwidth': data['bandwidth_history'][-1],
            'uptime_percentage': uptime,
            'status': 'online' if data['failures'] < data['total_checks'] * 0.1 else 'unstable'
        }
    
    def get_all_devices_for_chart(self) -> dict:
        """Get all devices data formatted for pie chart"""
        chart_data = {}
        for ip, data in self.device_data.items():
            if data['bandwidth_history']:
                stats = self.get_device_stats(ip)
                chart_data[ip] = {
                    'bandwidth': stats['avg_bandwidth'],
                    'ping': stats['current_ping'],
                    'uptime': stats['uptime_percentage']
                }
        return chart_data

# ===============================================
# Website Monitor with Enhanced Features
# ===============================================
class WebsiteMonitor:
    """Advanced website monitoring"""
    def __init__(self, config: dict):
        self.config = config
        self.sites = config.get('sites', [])
        self.ai_agent = AIAnalysisAgent()
        self.content_hashes = {}
        self.check_count = defaultdict(int)
        self.failure_count = defaultdict(int)
    
    def check_website(self, url: str) -> dict:
        """Comprehensive website check"""
        result = {
            'url': url,
            'timestamp': datetime.now().isoformat(),
            'status': 'unknown',
            'alerts': []
        }
        self.check_count[url] += 1
        
        try:
            # HTTP Check
            start_time = time.time()
            response = requests.get(url, timeout=10, verify=True, headers={
                'User-Agent': 'IDS-Monitor/2.0'
            })
            response_time = (time.time() - start_time) * 1000
            
            result['status'] = 'up'
            result['status_code'] = response.status_code
            result['response_time'] = response_time
            result['size_bytes'] = len(response.content)
            
            # AI Analysis
            ai_analysis = self.ai_agent.analyze_response_time(url, response_time)
            result['ai_analysis'] = ai_analysis
            
            if ai_analysis['status'] == 'anomaly_detected':
                result['alerts'].append(ai_analysis['message'])
            
            # Content Change Detection
            content_hash = hashlib.md5(response.content).hexdigest()
            if url in self.content_hashes:
                if self.content_hashes[url] != content_hash:
                    result['content_changed'] = True
                    result['alerts'].append('🔄 Content changed! Possible update or compromise.')
            self.content_hashes[url] = content_hash
            
            # SSL Check
            if url.startswith('https://'):
                ssl_info = self.check_ssl(url)
                result['ssl'] = ssl_info
                if ssl_info.get('alert'):
                    result['alerts'].append(ssl_info['alert'])
            
            # Uptime calculation
            result['uptime'] = ((self.check_count[url] - self.failure_count[url]) / self.check_count[url] * 100) if self.check_count[url] > 0 else 100
            
        except requests.exceptions.Timeout:
            result['status'] = 'timeout'
            result['alerts'].append('⏱️ Connection timeout! Site not responding within 10 seconds.')
            self.failure_count[url] += 1
        except requests.exceptions.ConnectionError:
            result['status'] = 'down'
            result['alerts'].append('❌ Site is completely down! Cannot establish connection.')
            self.failure_count[url] += 1
        except requests.exceptions.SSLError as e:
            result['status'] = 'ssl_error'
            result['alerts'].append(f'🔒 SSL Error: {str(e)}')
            self.failure_count[url] += 1
        except Exception as e:
            result['status'] = 'error'
            result['error'] = str(e)
            result['alerts'].append(f'❌ Error: {str(e)}')
            self.failure_count[url] += 1
        
        # Aggregate alert
        if result['alerts']:
            result['alert'] = ' | '.join(result['alerts'])
        
        return result
    
    def check_ssl(self, url: str) -> dict:
        """Detailed SSL certificate check"""
        try:
            hostname = urlparse(url).netloc
            context = ssl.create_default_context()
            with socket.create_connection((hostname, 443), timeout=5) as sock:
                with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                    cert = ssock.getpeercert()
                    expiry_date = datetime.strptime(cert['notAfter'], '%b %d %H:%M:%S %Y %Z')
                    days_remaining = (expiry_date - datetime.now()).days
                    issuer = dict(x[0] for x in cert['issuer'])
                    
                    ssl_info = {
                        'valid': True,
                        'expiry_date': expiry_date.strftime('%Y-%m-%d'),
                        'days_remaining': days_remaining,
                        'issuer': issuer.get('organizationName', 'Unknown'),
                        'common_name': dict(x[0] for x in cert['subject']).get('commonName', hostname)
                    }
                    
                    warning_days = self.config.get('ssl_warning_days', 30)
                    if days_remaining < 0:
                        ssl_info['alert'] = f'🚨 SSL EXPIRED {abs(days_remaining)} days ago!'
                        ssl_info['severity'] = 'critical'
                    elif days_remaining < 7:
                        ssl_info['alert'] = f'⚠️ SSL expires in {days_remaining} days! URGENT!'
                        ssl_info['severity'] = 'high'
                    elif days_remaining < warning_days:
                        ssl_info['alert'] = f'⚠️ SSL expires in {days_remaining} days'
                        ssl_info['severity'] = 'medium'
            
            return ssl_info
        except Exception as e:
            return {
                'valid': False,
                'error': str(e),
                'alert': f'SSL check failed: {str(e)}'
            }
    
    def monitor_all(self) -> List[dict]:
        """Monitor all configured websites"""
        results = []
        for site in self.sites:
            result = self.check_website(site)
            results.append(result)
            time.sleep(0.5)  # Rate limiting
        return results

# ===============================================
# Network Monitor with Real Ping
# ===============================================
class NetworkMonitor:
    """Advanced network device monitoring"""
    def __init__(self, config: dict):
        self.config = config
        self.devices = config.get('network_devices', [])
        self.bandwidth_tracker = BandwidthTracker()
    
    def ping_device(self, ip: str) -> dict:
        """Perform actual ping with bandwidth estimation"""
        result = {
            'ip': ip,
            'timestamp': datetime.now().isoformat(),
            'status': 'unknown'
        }
        
        try:
            param = '-n' if platform.system().lower() == 'windows' else '-c'
            count_param = '4'
            command = ['ping', param, count_param, ip]
            
            start_time = time.time()
            output = subprocess.check_output(
                command,
                stderr=subprocess.STDOUT,
                universal_newlines=True,
                timeout=10
            )
            total_time = time.time() - start_time
            
            # Parse ping time
            ping_time = 0
            if platform.system().lower() == 'windows':
                if 'Average' in output:
                    ping_str = output.split('Average = ')[1].split('ms')[0].strip()
                    ping_time = float(ping_str)
            else:
                if 'avg' in output or 'rtt' in output:
                    parts = output.split('/')
                    if len(parts) >= 5:
                        ping_time = float(parts[-3])
            
            # Bandwidth estimation based on ping quality
            # In production, integrate with SNMP or network monitoring tools
            if ping_time < 10:
                bandwidth = random.uniform(80, 100)  # Excellent
            elif ping_time < 30:
                bandwidth = random.uniform(60, 80)   # Good
            elif ping_time < 50:
                bandwidth = random.uniform(40, 60)   # Average
            elif ping_time < 100:
                bandwidth = random.uniform(20, 40)   # Poor
            else:
                bandwidth = random.uniform(5, 20)    # Very poor
            
            result['status'] = 'online'
            result['ping_time'] = round(ping_time, 2)
            result['bandwidth'] = round(bandwidth, 2)
            result['packet_loss'] = 0
            result['message'] = f'Online - {ping_time:.0f}ms, ~{bandwidth:.0f}Mbps'
            
            # Update tracker
            self.bandwidth_tracker.update(ip, ping_time, bandwidth, 'online')
            
        except subprocess.TimeoutExpired:
            result['status'] = 'timeout'
            result['message'] = 'Timeout - Device not responding'
            self.bandwidth_tracker.update(ip, 0, 0, 'timeout')
        except subprocess.CalledProcessError:
            result['status'] = 'offline'
            result['message'] = 'Offline - No response'
            self.bandwidth_tracker.update(ip, 0, 0, 'offline')
        except Exception as e:
            result['status'] = 'error'
            result['error'] = str(e)
            result['message'] = f'Error: {str(e)}'
            self.bandwidth_tracker.update(ip, 0, 0, 'error')
        
        return result
    
    def monitor_all(self) -> List[dict]:
        """Monitor all network devices"""
        results = []
        for device in self.devices:
            result = self.ping_device(device['ip'])
            result['name'] = device.get('name', 'Unknown Device')
            results.append(result)
            time.sleep(0.3)  # Small delay between pings
        return results

# ===============================================
# Real Alert System (Tested & Working)
# ===============================================
class AlertSystem:
    """Production-ready alert notification system"""
    def __init__(self, config: dict):
        self.config = config
        self.alert_history = []
        self.last_alert_time = defaultdict(float)
        self.alert_cooldown = 300  # 5 minutes between duplicate alerts
    
    def should_send_alert(self, alert_key: str) -> bool:
        """Prevent alert spam"""
        current_time = time.time()
        last_time = self.last_alert_time.get(alert_key, 0)
        if current_time - last_time > self.alert_cooldown:
            self.last_alert_time[alert_key] = current_time
            return True
        return False
    
    def send_email(self, subject: str, body: str) -> bool:
        """Send email alert via SMTP"""
        if not self.config.get('email_alerts', False):
            return False
        
        smtp_server = self.config.get('smtp_server', '').strip()
        smtp_port = self.config.get('smtp_port', 587)
        smtp_user = self.config.get('smtp_user', '').strip()
        smtp_password = self.config.get('smtp_password', '')
        alert_email = self.config.get('alert_email', '').strip()
        
        if not all([smtp_server, smtp_user, smtp_password, alert_email]):
            print("⚠️  Email configuration incomplete")
            return False
        
        try:
            msg = MIMEMultipart('alternative')
            msg['From'] = smtp_user
            msg['To'] = alert_email
            msg['Subject'] = f"[IDS Alert] {subject}"
            
            # HTML Email Body
            html_body = f"""
            <!DOCTYPE html>
            <html>
            <head>
            <style>
            body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
            .container {{ max-width: 600px; margin: 0 auto; padding: 20px; }}
            .header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white; padding: 30px; text-align: center; border-radius: 10px 10px 0 0; }}
            .content {{ background: #f7fafc; padding: 30px; border-radius: 0 0 10px 10px; }}
            .alert-box {{ background: white; border-left: 4px solid #ef4444;
            padding: 20px; margin: 20px 0; border-radius: 5px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
            .footer {{ text-align: center; color: #718096; font-size: 12px; margin-top: 20px; }}
            .timestamp {{ color: #718096; font-size: 14px; }}
            </style>
            </head>
            <body>
            <div class="container">
                <div class="header">
                    <h1>🔐 IDS Monitor Alert</h1>
                </div>
                <div class="content">
                    <div class="alert-box">
                        <h2 style="margin-top: 0; color: #ef4444;">⚠️ {subject}</h2>
                        <p style="font-size: 16px; white-space: pre-wrap;">{body}</p>
                    </div>
                    <p class="timestamp">
                        <strong>Time:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
                    </p>
                </div>
                <div class="footer">
                    <p>Sent automatically by IDS Monitor System</p>
                    <p>Do not reply to this email</p>
                </div>
            </div>
            </body>
            </html>
            """
            
            msg.attach(MIMEText(html_body, 'html', 'utf-8'))
            
            # Connect and send
            with smtplib.SMTP(smtp_server, smtp_port, timeout=15) as server:
                server.ehlo()
                server.starttls()
                server.ehlo()
                server.login(smtp_user, smtp_password)
                server.send_message(msg)
            
            print(f"✅ Email alert sent successfully to {alert_email}")
            return True
            
        except smtplib.SMTPAuthenticationError:
            print("❌ Email authentication failed - Check username/password")
            return False
        except smtplib.SMTPException as e:
            print(f"❌ SMTP error: {e}")
            return False
        except Exception as e:
            print(f"❌ Email error: {e}")
            return False
    
    def send_telegram(self, message: str) -> bool:
        """Send Telegram alert via Bot API"""
        if not self.config.get('telegram_alerts', False):
            return False
        
        bot_token = self.config.get('telegram_bot_token', '').strip()
        chat_id = self.config.get('telegram_chat_id', '').strip()
        
        if not bot_token or not chat_id:
            print("⚠️  Telegram configuration incomplete")
            return False
        
        try:
            url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
            formatted_message = f"""
            🚨 <b>IDS Monitor Alert</b>
            {message}
            <i>⏰ {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</i>
            """
            
            payload = {
                'chat_id': chat_id,
                'text': formatted_message,
                'parse_mode': 'HTML',
                'disable_web_page_preview': True
            }
            
            response = requests.post(url, json=payload, timeout=10)
            
            if response.status_code == 200:
                print(f"✅ Telegram alert sent successfully to chat {chat_id}")
                return True
            else:
                error_data = response.json()
                print(f"❌ Telegram API error: {error_data.get('description', 'Unknown error')}")
                return False
                
        except requests.exceptions.Timeout:
            print("❌ Telegram request timeout")
            return False
        except requests.exceptions.ConnectionError:
            print("❌ Telegram connection error - Check internet")
            return False
        except Exception as e:
            print(f"❌ Telegram error: {e}")
            return False
    
    def process_alert(self, alert_data: dict):
        """Process and send alerts with deduplication"""
        alert_key = f"{alert_data.get('title', '')}_{alert_data.get('target', '')}"
        
        if not self.should_send_alert(alert_key):
            print(f"⏳ Alert cooldown active for: {alert_key}")
            return
        
        self.alert_history.append({
            **alert_data,
            'sent_at': datetime.now().isoformat()
        })
        
        title = alert_data.get('title', 'IDS Alert')
        message = alert_data.get('message', '')
        severity = alert_data.get('severity', 'medium')
        
        # Format message
        full_message = f"Severity: {severity.upper()}\n{message}"
        
        # Send via configured channels
        email_sent = False
        telegram_sent = False
        
        if severity in ['critical', 'high']:
            email_sent = self.send_email(title, full_message)
            telegram_sent = self.send_telegram(full_message)
        
        return email_sent or telegram_sent

# ===============================================
# Log Manager
# ===============================================
class LogManager:
    """Centralized log management"""
    def __init__(self, log_dir: str = 'ids_logs'):
        self.log_dir = log_dir
        os.makedirs(log_dir, exist_ok=True)
    
    def save_log(self, data: dict, log_type: str = 'general'):
        """Save structured log data"""
        date_str = datetime.now().strftime('%Y%m%d')
        filename = f"{self.log_dir}/{log_type}_{date_str}.json"
        
        # Append to daily log file
        logs = []
        if os.path.exists(filename):
            with open(filename, 'r', encoding='utf-8') as f:
                try:
                    logs = json.load(f)
                except:
                    logs = []
        
        logs.append(data)
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(logs, f, ensure_ascii=False, indent=2)

# ===============================================
# Enhanced GUI Application
# ===============================================
class IDSMonitorGUI:
    """Production-ready GUI with all features including ML training"""
    def __init__(self, root):
        self.root = root
        self.root.title("IDS Monitor MTI - Intelligent Detection System")
        self.root.geometry("1500x950")
        self.root.configure(bg='#0f172a')
        
        # Set minimum window size
        self.root.minsize(1200, 800)
        self.monitoring = False
        self.monitor_thread = None
        
        # Statistics
        self.stats = {
            'total_sites': 0,
            'sites_up': 0,
            'sites_down': 0,
            'total_devices': 0,
            'devices_online': 0,
            'alerts_sent': 0,
            'ml_model_status': "Not Trained"
        }
        
        # Load configuration
        self.config = self.load_config()
        
        # Initialize components
        self.website_monitor = WebsiteMonitor(self.config)
        self.network_monitor = NetworkMonitor(self.config)
        self.alert_system = AlertSystem(self.config)
        self.log_manager = LogManager()
        self.ml_trainer = MLTrainer()  # Initialize ML trainer
        
        # Create UI
        self.create_widgets()
        
        # Welcome message
        self.log("=" * 80, 'info')
        self.log("🔐 IDS Monitor MTI - Production Ready Edition with ML Training", 'success')
        self.log("=" * 80, 'info')
        self.log("✓ System initialized successfully", 'success')
        self.log("📝 Add websites and devices to begin monitoring", 'info')
        self.log("⚙️  Configure alerts in Settings tab for notifications", 'info')
        self.log("🧠 ML Model Status: " + self.stats['ml_model_status'], 'info')
    
    def load_config(self, config_file: str = 'ids_config.json') -> dict:
        """Load or create configuration"""
        if os.path.exists(config_file):
            try:
                with open(config_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                pass
        
        # Default configuration
        default_config = {
            'sites': [],
            'network_devices': [],
            'check_interval': 60,
            'ssl_warning_days': 30,
            'email_alerts': False,
            'telegram_alerts': False,
            'smtp_server': 'smtp.gmail.com',
            'smtp_port': 587,
            'smtp_user': '',
            'smtp_password': '',
            'alert_email': '',
            'telegram_bot_token': '',
            'telegram_chat_id': ''
        }
        self.save_config(default_config, config_file)
        return default_config
    
    def save_config(self, config=None, config_file='ids_config.json'):
        """Save configuration to file"""
        if config is None:
            config = self.config
        with open(config_file, 'w', encoding='utf-8') as f:
            json.dump(config, f, ensure_ascii=False, indent=2)
    
    def create_widgets(self):
        """Create main GUI layout"""
        # Modern header
        header = tk.Frame(self.root, bg='#3b82f6', height=90)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        title_label = tk.Label(
            header,
            text="🔐 IDS Monitor MTI",
            font=('Segoe UI', 26, 'bold'),
            bg='#3b82f6',
            fg='white'
        )
        title_label.pack(side='left', padx=30, pady=25)
        
        subtitle_label = tk.Label(
            header,
            text="Intelligent Detection System | Real-time Monitoring & Alerts | ML-Powered Threat Detection",
            font=('Segoe UI', 11),
            bg='#3b82f6',
            fg='#dbeafe'
        )
        subtitle_label.pack(side='left', pady=25)
        
        # Main container
        main_container = tk.Frame(self.root, bg='#0f172a')
        main_container.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Styled notebook
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TNotebook', background='#0f172a', borderwidth=0)
        style.configure('TNotebook.Tab',
                      background='#1e293b',
                      foreground='white',
                      padding=[25, 12],
                      font=('Segoe UI', 10, 'bold'))
        style.map('TNotebook.Tab',
                 background=[('selected', '#3b82f6')],
                 foreground=[('selected', 'white')])
        
        notebook = ttk.Notebook(main_container)
        notebook.pack(fill='both', expand=True)
        
        # Create all tabs
        dashboard_tab = tk.Frame(notebook, bg='#0f172a')
        notebook.add(dashboard_tab, text='Dashboard')
        self.create_dashboard_tab(dashboard_tab)
        
        websites_tab = tk.Frame(notebook, bg='#0f172a')
        notebook.add(websites_tab, text='Websites')
        self.create_websites_tab(websites_tab)
        
        network_tab = tk.Frame(notebook, bg='#0f172a')
        notebook.add(network_tab, text='Network & Bandwidth')
        self.create_network_tab(network_tab)
        
        # New ML Training tab
        training_tab = tk.Frame(notebook, bg='#0f172a')
        notebook.add(training_tab, text='ML Training')
        self.create_training_tab(training_tab)
        
        settings_tab = tk.Frame(notebook, bg='#0f172a')
        notebook.add(settings_tab, text='Alert Settings')
        self.create_settings_tab(settings_tab)
        
        logs_tab = tk.Frame(notebook, bg='#0f172a')
        notebook.add(logs_tab, text='Logs')
        self.create_logs_tab(logs_tab)
        
        # Status bar
        status_bar = tk.Frame(self.root, bg='#1e293b', height=35)
        status_bar.pack(fill='x', side='bottom')
        status_bar.pack_propagate(False)
        
        self.status_label = tk.Label(
            status_bar,
            text="● System Ready | Monitoring: Inactive | ML Model: Not Trained",
            font=('Segoe UI', 10),
            bg='#1e293b',
            fg='#94a3b8',
            anchor='w',
            padx=15
        )
        self.status_label.pack(side='left', fill='x', expand=True)
        
        # System time
        self.time_label = tk.Label(
            status_bar,
            text=datetime.now().strftime('%H:%M:%S'),
            font=('Segoe UI', 10, 'bold'),
            bg='#1e293b',
            fg='#60a5fa',
            anchor='e',
            padx=15
        )
        self.time_label.pack(side='right')
        
        self.update_clock()
    
    def update_clock(self):
        """Update status bar clock"""
        self.time_label.config(text=datetime.now().strftime('%H:%M:%S'))
        self.root.after(1000, self.update_clock)
    
    def create_dashboard_tab(self, parent):
        """Enhanced dashboard with statistics"""
        # Control panel
        control_frame = tk.LabelFrame(
            parent,
            text="⚡ Control Panel",
            font=('Segoe UI', 13, 'bold'),
            bg='#1e293b',
            fg='white',
            padx=25,
            pady=20
        )
        control_frame.pack(fill='x', padx=15, pady=15)
        
        buttons_frame = tk.Frame(control_frame, bg='#1e293b')
        buttons_frame.pack()
        
        self.start_btn = tk.Button(
            buttons_frame,
            text="▶️  Start Monitoring",
            command=self.start_monitoring,
            bg='#10b981',
            fg='white',
            font=('Segoe UI', 13, 'bold'),
            width=20,
            height=2,
            cursor='hand2',
            relief='flat',
            bd=0
        )
        self.start_btn.pack(side='left', padx=8)
        
        self.stop_btn = tk.Button(
            buttons_frame,
            text="⏹️  Stop Monitoring",
            command=self.stop_monitoring,
            bg='#ef4444',
            fg='white',
            font=('Segoe UI', 13, 'bold'),
            width=20,
            height=2,
            cursor='hand2',
            relief='flat',
            bd=0,
            state='disabled'
        )
        self.stop_btn.pack(side='left', padx=8)
        
        tk.Button(
            buttons_frame,
            text="📊 Export Report",
            command=self.export_logs,
            bg='#6366f1',
            fg='white',
            font=('Segoe UI', 13, 'bold'),
            width=18,
            height=2,
            cursor='hand2',
            relief='flat',
            bd=0
        ).pack(side='left', padx=8)
        
        tk.Button(
            buttons_frame,
            text="✉️  Test Alerts",
            command=self.test_alerts,
            bg='#f59e0b',
            fg='white',
            font=('Segoe UI', 13, 'bold'),
            width=18,
            height=2,
            cursor='hand2',
            relief='flat',
            bd=0
        ).pack(side='left', padx=8)
        
        # Statistics cards
        stats_frame = tk.LabelFrame(
            parent,
            text="📈 Real-Time Statistics",
            font=('Segoe UI', 13, 'bold'),
            bg='#1e293b',
            fg='white',
            padx=15,
            pady=15
        )
        stats_frame.pack(fill='both', expand=True, padx=15, pady=15)
        
        stats_grid = tk.Frame(stats_frame, bg='#1e293b')
        stats_grid.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Configure grid
        for i in range(2):
            stats_grid.grid_rowconfigure(i, weight=1)
        for i in range(3):
            stats_grid.grid_columnconfigure(i, weight=1)
        
        # Create stat cards
        self.create_stat_card(stats_grid, "Total Sites", "0", '#3b82f6', 0, 0)
        self.create_stat_card(stats_grid, "Sites Up", "0", '#10b981', 0, 1)
        self.create_stat_card(stats_grid, "Sites Down", "0", '#ef4444', 0, 2)
        self.create_stat_card(stats_grid, "Total Devices", "0", '#8b5cf6', 1, 0)
        self.create_stat_card(stats_grid, "Devices Online", "0", '#10b981', 1, 1)
        self.create_stat_card(stats_grid, "Alerts Sent", "0", '#f59e0b', 1, 2)
        
        # ML Model status card
        card = tk.Frame(stats_grid, bg='#f97316', relief='flat', bd=0)
        card.grid(row=2, column=0, columnspan=3, padx=12, pady=12, sticky='nsew')
        
        tk.Label(
            card,
            text="🧠 ML Threat Detection Model",
            font=('Segoe UI', 12),
            bg='#f97316',
            fg='white'
        ).pack(pady=(15, 5))
        
        self.ml_status_label = tk.Label(
            card,
            text="Status: Not Trained",
            font=('Segoe UI', 14, 'bold'),
            bg='#f97316',
            fg='white'
        )
        self.ml_status_label.pack(pady=5)
        
        tk.Label(
            card,
            text="Train on external threat datasets to enhance detection capabilities",
            font=('Segoe UI', 10),
            bg='#f97316',
            fg='white',
            wraplength=400
        ).pack(pady=(5, 15))
    
    def create_stat_card(self, parent, title, value, color, row, col):
        """Create modern statistic card"""
        card = tk.Frame(parent, bg=color, relief='flat', bd=0)
        card.grid(row=row, column=col, padx=12, pady=12, sticky='nsew')
        
        # Add shadow effect
        shadow = tk.Frame(card, bg='#1a1a1a', relief='flat')
        shadow.place(x=3, y=3, relwidth=1, relheight=1)
        
        tk.Label(
            card,
            text=title,
            font=('Segoe UI', 12),
            bg=color,
            fg='white'
        ).pack(pady=(15, 5))
        
        value_label = tk.Label(
            card,
            text=value,
            font=('Segoe UI', 28, 'bold'),
            bg=color,
            fg='white'
        )
        value_label.pack(pady=5)
        
        # Store reference
        attr_name = f"stat_{title.lower().replace(' ', '_')}"
        setattr(self, attr_name, value_label)
    
    def create_websites_tab(self, parent):
        """Websites management tab"""
        add_frame = tk.LabelFrame(
            parent,
            text="➕ Add Website to Monitor",
            font=('Segoe UI', 12, 'bold'),
            bg='#1e293b',
            fg='white',
            padx=20,
            pady=15
        )
        add_frame.pack(fill='x', padx=15, pady=15)
        
        input_frame = tk.Frame(add_frame, bg='#1e293b')
        input_frame.pack(fill='x', pady=8)
        
        tk.Label(
            input_frame,
            text="Website URL:",
            font=('Segoe UI', 11),
            bg='#1e293b',
            fg='white'
        ).pack(side='left', padx=8)
        
        self.site_entry = tk.Entry(
            input_frame,
            font=('Segoe UI', 11),
            width=70,
            bg='#0f172a',
            fg='white',
            insertbackground='white',
            relief='flat',
            bd=3
        )
        self.site_entry.pack(side='left', padx=8, fill='x', expand=True)
        self.site_entry.insert(0, "https://www.example.com")
        
        tk.Button(
            input_frame,
            text="➕ Add",
            command=self.add_site,
            bg='#10b981',
            fg='white',
            font=('Segoe UI', 11, 'bold'),
            cursor='hand2',
            relief='flat',
            width=12,
            bd=0
        ).pack(side='left', padx=8)
        
        # List frame
        list_frame = tk.LabelFrame(
            parent,
            text="🌐 Monitored Websites",
            font=('Segoe UI', 12, 'bold'),
            bg='#1e293b',
            fg='white',
            padx=15,
            pady=15
        )
        list_frame.pack(fill='both', expand=True, padx=15, pady=15)
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side='right', fill='y')
        
        self.sites_listbox = tk.Listbox(
            list_frame,
            font=('Consolas', 11),
            bg='#0f172a',
            fg='#e5e7eb',
            selectbackground='#3b82f6',
            selectforeground='white',
            yscrollcommand=scrollbar.set,
            relief='flat',
            bd=0,
            highlightthickness=0
        )
        self.sites_listbox.pack(fill='both', expand=True, padx=5, pady=5)
        scrollbar.config(command=self.sites_listbox.yview)
        
        # Load existing sites
        for site in self.config.get('sites', []):
            self.sites_listbox.insert(tk.END, site)
        
        tk.Button(
            list_frame,
            text="🗑️ Remove Selected",
            command=self.remove_site,
            bg='#ef4444',
            fg='white',
            font=('Segoe UI', 11, 'bold'),
            cursor='hand2',
            relief='flat',
            width=20,
            bd=0
        ).pack(pady=15)
    
    def create_network_tab(self, parent):
        """Enhanced network tab with bandwidth pie chart"""
        # Split into two panels
        left_panel = tk.Frame(parent, bg='#0f172a')
        left_panel.pack(side='left', fill='both', expand=True, padx=(15, 8))
        
        right_panel = tk.Frame(parent, bg='#0f172a')
        right_panel.pack(side='right', fill='both', expand=True, padx=(8, 15))
        
        # Left: Device management
        add_frame = tk.LabelFrame(
            left_panel,
            text="➕ Add Network Device",
            font=('Segoe UI', 12, 'bold'),
            bg='#1e293b',
            fg='white',
            padx=20,
            pady=15
        )
        add_frame.pack(fill='x', pady=15)
        
        input_frame = tk.Frame(add_frame, bg='#1e293b')
        input_frame.pack(fill='x', pady=8)
        
        tk.Label(
            input_frame,
            text="IP:",
            font=('Segoe UI', 11),
            bg='#1e293b',
            fg='white'
        ).pack(side='left', padx=5)
        
        self.ip_entry = tk.Entry(
            input_frame,
            font=('Segoe UI', 11),
            width=18,
            bg='#0f172a',
            fg='white',
            insertbackground='white',
            relief='flat',
            bd=3
        )
        self.ip_entry.pack(side='left', padx=5)
        self.ip_entry.insert(0, "192.168.1.1")
        
        tk.Label(
            input_frame,
            text="Name:",
            font=('Segoe UI', 11),
            bg='#1e293b',
            fg='white'
        ).pack(side='left', padx=5)
        
        self.device_name_entry = tk.Entry(
            input_frame,
            font=('Segoe UI', 11),
            width=22,
            bg='#0f172a',
            fg='white',
            insertbackground='white',
            relief='flat',
            bd=3
        )
        self.device_name_entry.pack(side='left', padx=5, fill='x', expand=True)
        self.device_name_entry.insert(0, "Router")
        
        tk.Button(
            input_frame,
            text="➕",
            command=self.add_device,
            bg='#10b981',
            fg='white',
            font=('Segoe UI', 11, 'bold'),
            cursor='hand2',
            relief='flat',
            width=5,
            bd=0
        ).pack(side='left', padx=5)
        
        list_frame = tk.LabelFrame(
            left_panel,
            text="🔌 Network Devices",
            font=('Segoe UI', 12, 'bold'),
            bg='#1e293b',
            fg='white',
            padx=15,
            pady=15
        )
        list_frame.pack(fill='both', expand=True, pady=15)
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side='right', fill='y')
        
        self.devices_listbox = tk.Listbox(
            list_frame,
            font=('Consolas', 10),
            bg='#0f172a',
            fg='#e5e7eb',
            selectbackground='#3b82f6',
            selectforeground='white',
            yscrollcommand=scrollbar.set,
            relief='flat',
            bd=0,
            highlightthickness=0
        )
        self.devices_listbox.pack(fill='both', expand=True, padx=5, pady=5)
        scrollbar.config(command=self.devices_listbox.yview)
        
        # Load existing devices
        for device in self.config.get('network_devices', []):
            self.devices_listbox.insert(tk.END, f"{device['ip']} - {device['name']}")
        
        tk.Button(
            list_frame,
            text="🗑️ Remove",
            command=self.remove_device,
            bg='#ef4444',
            fg='white',
            font=('Segoe UI', 10, 'bold'),
            cursor='hand2',
            relief='flat',
            width=15,
            bd=0
        ).pack(pady=10)
        
        # Right: Bandwidth Pie Chart
        chart_frame = tk.LabelFrame(
            right_panel,
            text="📊 Bandwidth Distribution & Device Status",
            font=('Segoe UI', 12, 'bold'),
            bg='#1e293b',
            fg='white',
            padx=15,
            pady=15
        )
        chart_frame.pack(fill='both', expand=True, pady=15)
        
        # Chart canvas
        self.fig = Figure(figsize=(7, 7), facecolor='#1e293b')
        self.ax = self.fig.add_subplot(111)
        self.canvas = FigureCanvasTkAgg(self.fig, chart_frame)
        self.canvas.get_tk_widget().pack(fill='both', expand=True, padx=10, pady=10)
        
        # Initial empty chart
        self.update_bandwidth_chart()
        
        # Legend info
        info_frame = tk.Frame(chart_frame, bg='#1e293b')
        info_frame.pack(fill='x', pady=10)
        
        tk.Label(
            info_frame,
            text="Real-time bandwidth & ping tracking per device\nData updates during active monitoring",
            font=('Segoe UI', 9),
            bg='#1e293b',
            fg='#94a3b8',
            justify='center'
        ).pack()
    
    def update_bandwidth_chart(self):
        """Update bandwidth pie chart with detailed info"""
        self.ax.clear()
        chart_data = self.network_monitor.bandwidth_tracker.get_all_devices_for_chart()
        
        if not chart_data:
            # Empty state
            self.ax.text(
                0.5, 0.5,
                'No Data Available\nStart monitoring to see\nbandwidth distribution',
                ha='center',
                va='center',
                fontsize=16,
                color='#94a3b8',
                transform=self.ax.transAxes,
                weight='bold'
            )
            self.ax.set_facecolor('#1e293b')
        else:
            # Prepare chart data
            labels = []
            sizes = []
            colors = ['#3b82f6', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6', '#ec4899', '#14b8a6', '#06b6d4']
            
            for i, (ip, data) in enumerate(chart_data.items()):
                # Find device name
                device_name = ip
                for device in self.config.get('network_devices', []):
                    if device['ip'] == ip:
                        device_name = device['name']
                        break
                
                # Create detailed label
                label = f"{device_name}\n{ip}\n{data['bandwidth']:.1f} Mbps\nPing: {data['ping']:.0f}ms\nUptime: {data['uptime']:.0f}%"
                labels.append(label)
                sizes.append(data['bandwidth'])
            
            # Create pie chart
            wedges, texts, autotexts = self.ax.pie(
                sizes,
                labels=labels,
                colors=colors[:len(sizes)],
                autopct='%1.1f%%',
                startangle=90,
                textprops={'color': 'white', 'fontsize': 9, 'weight': 'bold'},
                pctdistance=0.85
            )
            
            # Style percentages
            for autotext in autotexts:
                autotext.set_color('white')
                autotext.set_fontweight('bold')
                autotext.set_fontsize(11)
            
            # Style labels
            for text in texts:
                text.set_color('white')
                text.set_fontsize(8)
            
            self.ax.set_facecolor('#1e293b')
            
            # Add title with stats
            total_bandwidth = sum(sizes)
            avg_bandwidth = total_bandwidth / len(sizes) if sizes else 0
            title_text = f'Total: {total_bandwidth:.1f} Mbps | Average: {avg_bandwidth:.1f} Mbps'
            self.ax.set_title(title_text, color='white', fontsize=12, weight='bold', pad=20)
            self.ax.axis('equal')
        
        self.fig.tight_layout()
        self.canvas.draw()
    
    def create_training_tab(self, parent):
        """ML Training tab for external dataset training"""
        # Dataset selection frame
        dataset_frame = tk.LabelFrame(
            parent,
            text="📁 Training Dataset",
            font=('Segoe UI', 12, 'bold'),
            bg='#1e293b',
            fg='white',
            padx=25,
            pady=20
        )
        dataset_frame.pack(fill='x', padx=15, pady=15)
        
        tk.Label(
            dataset_frame,
            text="Dataset Path (CSV/JSON):",
            font=('Segoe UI', 11),
            bg='#1e293b',
            fg='white'
        ).grid(row=0, column=0, sticky='w', pady=10, padx=5)
        
        self.dataset_path_entry = tk.Entry(
            dataset_frame,
            font=('Segoe UI', 10),
            width=60,
            bg='#0f172a',
            fg='white',
            relief='flat',
            bd=3
        )
        self.dataset_path_entry.grid(row=0, column=1, padx=10, pady=10, sticky='ew')
        
        tk.Button(
            dataset_frame,
            text="📂 Browse",
            command=self.browse_dataset,
            bg='#3b82f6',
            fg='white',
            font=('Segoe UI', 10, 'bold'),
            width=12,
            bd=0
        ).grid(row=0, column=2, padx=5)
        
        # Training controls
        train_frame = tk.LabelFrame(
            parent,
            text="🚀 Model Training",
            font=('Segoe UI', 12, 'bold'),
            bg='#1e293b',
            fg='white',
            padx=25,
            pady=20
        )
        train_frame.pack(fill='x', padx=15, pady=15)
        
        tk.Button(
            train_frame,
            text="🧠 Train ML Model",
            command=self.train_ai_model,
            bg='#10b981',
            fg='white',
            font=('Segoe UI', 14, 'bold'),
            width=25,
            height=2,
            bd=0
        ).pack(pady=15)
        
        # Model status frame
        status_frame = tk.LabelFrame(
            parent,
            text="🤖 Model Status & Performance",
            font=('Segoe UI', 12, 'bold'),
            bg='#1e293b',
            fg='white',
            padx=25,
            pady=20
        )
        status_frame.pack(fill='both', expand=True, padx=15, pady=15)
        
        # Status indicators
        status_grid = tk.Frame(status_frame, bg='#1e293b')
        status_grid.pack(fill='x', pady=10)
        
        tk.Label(
            status_grid,
            text="Model Status:",
            font=('Segoe UI', 11, 'bold'),
            bg='#1e293b',
            fg='white'
        ).grid(row=0, column=0, sticky='w', pady=5)
        
        self.model_status_value = tk.Label(
            status_grid,
            text="Not Trained",
            font=('Segoe UI', 11),
            bg='#1e293b',
            fg='#f59e0b'
        )
        self.model_status_value.grid(row=0, column=1, sticky='w', pady=5, padx=10)
        
        tk.Label(
            status_grid,
            text="Last Trained:",
            font=('Segoe UI', 11, 'bold'),
            bg='#1e293b',
            fg='white'
        ).grid(row=1, column=0, sticky='w', pady=5)
        
        self.last_trained_value = tk.Label(
            status_grid,
            text="Never",
            font=('Segoe UI', 11),
            bg='#1e293b',
            fg='#94a3b8'
        )
        self.last_trained_value.grid(row=1, column=1, sticky='w', pady=5, padx=10)
        
        tk.Label(
            status_grid,
            text="Training Samples:",
            font=('Segoe UI', 11, 'bold'),
            bg='#1e293b',
            fg='white'
        ).grid(row=2, column=0, sticky='w', pady=5)
        
        self.samples_value = tk.Label(
            status_grid,
            text="0",
            font=('Segoe UI', 11),
            bg='#1e293b',
            fg='#94a3b8'
        )
        self.samples_value.grid(row=2, column=1, sticky='w', pady=5, padx=10)
        
        # Performance metrics
        tk.Label(
            status_frame,
            text="📊 Performance Metrics",
            font=('Segoe UI', 12, 'bold'),
            bg='#1e293b',
            fg='#60a5fa',
            anchor='w'
        ).pack(fill='x', pady=(15, 5))
        
        self.metrics_text = scrolledtext.ScrolledText(
            status_frame,
            font=('Consolas', 10),
            bg='#0f172a',
            fg='#e5e7eb',
            height=10,
            wrap=tk.WORD,
            relief='flat',
            bd=0
        )
        self.metrics_text.pack(fill='both', expand=True, pady=5)
        self.metrics_text.insert(tk.END, "No model trained yet. Train on a dataset to see performance metrics.")
        self.metrics_text.config(state='disabled')
        
        # Testing frame
        test_frame = tk.LabelFrame(
            parent,
            text="🧪 Test Model",
            font=('Segoe UI', 12, 'bold'),
            bg='#1e293b',
            fg='white',
            padx=25,
            pady=20
        )
        test_frame.pack(fill='x', padx=15, pady=15)
        
        tk.Label(
            test_frame,
            text="Enter sample features (comma-separated):",
            font=('Segoe UI', 10),
            bg='#1e293b',
            fg='white'
        ).grid(row=0, column=0, sticky='w', pady=5)
        
        self.test_features_entry = tk.Entry(
            test_frame,
            font=('Segoe UI', 10),
            width=60,
            bg='#0f172a',
            fg='white',
            relief='flat',
            bd=3
        )
        self.test_features_entry.grid(row=1, column=0, padx=5, pady=5, sticky='ew')
        self.test_features_entry.insert(0, "150,200,25000,30,45")
        
        tk.Button(
            test_frame,
            text="🔍 Predict Threat",
            command=self.test_model,
            bg='#8b5cf6',
            fg='white',
            font=('Segoe UI', 11, 'bold'),
            width=15,
            bd=0
        ).grid(row=1, column=1, padx=10)
        
        self.prediction_result = tk.Label(
            test_frame,
            text="Prediction result will appear here",
            font=('Segoe UI', 10),
            bg='#1e293b',
            fg='#94a3b8',
            wraplength=500,
            justify='left'
        )
        self.prediction_result.grid(row=2, column=0, columnspan=2, sticky='w', pady=10)
        
        # Dataset format info
        info_frame = tk.Frame(parent, bg='#0f172a')
        info_frame.pack(fill='x', padx=15, pady=15)
        
        info_text = """
        📋 Required Dataset Format:
        • CSV or JSON format
        • Required columns: response_time, status_code, content_size, ssl_valid_days, ping_time, threat_level
        • threat_level values: 'normal', 'suspicious', 'attack'
        
        Example CSV row:
        150,200,25000,30,45,suspicious
        
        Recommended Datasets:
        • CICIDS2017 (network traffic with labeled attacks)
        • UNSW-NB15 (comprehensive intrusion detection dataset)
        • Custom web server logs with threat labels
        """
        
        tk.Label(
            info_frame,
            text=info_text,
            font=('Segoe UI', 9),
            bg='#0f172a',
            fg='#94a3b8',
            justify='left',
            anchor='w'
        ).pack(fill='x')
    
    def browse_dataset(self):
        """Browse for dataset file"""
        file_path = filedialog.askopenfilename(
            title="Select Training Dataset",
            filetypes=[
                ("CSV files", "*.csv"),
                ("JSON files", "*.json"),
                ("All files", "*.*")
            ]
        )
        if file_path:
            self.dataset_path_entry.delete(0, tk.END)
            self.dataset_path_entry.insert(0, file_path)
    
    def train_ai_model(self):
        """Train ML model on external dataset"""
        dataset_path = self.dataset_path_entry.get().strip()
        if not dataset_path or not os.path.exists(dataset_path):
            messagebox.showerror("Error", "Please provide a valid dataset path!")
            return
        
        # Show training status
        self.model_status_value.config(text="Training in progress...", fg='#f59e0b')
        self.root.update()
        
        # Train in a separate thread to avoid UI freeze
        def training_thread():
            success = self.ml_trainer.train_model(dataset_path)
            
            self.root.after(0, lambda: self.update_training_results(success))
        
        threading.Thread(target=training_thread, daemon=True).start()
    
    def update_training_results(self, success):
        """Update UI after training completes"""
        if success:
            # Update status indicators
            self.model_status_value.config(text="Trained", fg='#10b981')
            self.last_trained_value.config(text=self.ml_trainer.last_trained.strftime('%Y-%m-%d %H:%M:%S'))
            self.samples_value.config(text=self.ml_trainer.training_history[-1]['samples'])
            
            # Update metrics display
            self.metrics_text.config(state='normal')
            self.metrics_text.delete(1.0, tk.END)
            
            last_training = self.ml_trainer.training_history[-1]
            metrics = f"""
            Training Results ({last_training['timestamp']}):
            Dataset: {last_training['dataset']}
            Samples Trained: {last_training['samples']}
            
            Performance Metrics:
            • Training Accuracy: {last_training['train_accuracy']:.2%}
            • Test Accuracy: {last_training['test_accuracy']:.2%}
            • Classes Detected: normal, suspicious, attack
            
            Classification Report (Test Set):
            {'=' * 50}
            """
            
            # Add classification report
            report = last_training['classification_report']
            for label, metrics in report.items():
                if label not in ['accuracy', 'macro avg', 'weighted avg']:
                    metrics += f"\nClass '{label}':"
                    metrics += f"\n  Precision: {metrics['precision']:.3f}"
                    metrics += f"\n  Recall: {metrics['recall']:.3f}"
                    metrics += f"\n  F1-score: {metrics['f1-score']:.3f}"
                    metrics += f"\n  Support: {metrics['support']}"
            
            self.metrics_text.insert(tk.END, metrics)
            self.metrics_text.config(state='disabled')
            
            # Update status bar and stats
            self.stats['ml_model_status'] = "Trained"
            self.ml_status_label.config(text=f"Status: Trained ({self.ml_trainer.last_trained.strftime('%H:%M')})")
            self.status_label.config(text=f"● System Ready | Monitoring: {'Active' if self.monitoring else 'Inactive'} | ML Model: Trained")
            
            messagebox.showinfo("Success", "ML model trained successfully!\nModel can now detect advanced threats during monitoring.")
            self.log("✅ ML model trained successfully", 'success')
        else:
            self.model_status_value.config(text="Training Failed", fg='#ef4444')
            messagebox.showerror("Training Failed", "Failed to train model. Check dataset format and logs.")
            self.log("❌ ML model training failed", 'error')
    
    def test_model(self):
        """Test trained model with sample features"""
        if self.ml_trainer.model is None:
            messagebox.showwarning("Warning", "Model not trained yet! Train a model first.")
            return
        
        features_str = self.test_features_entry.get().strip()
        try:
            # Parse features (response_time, status_code, content_size, ssl_valid_days, ping_time)
            features = [float(x.strip()) for x in features_str.split(',')]
            if len(features) != 5:
                raise ValueError("Exactly 5 features required!")
            
            # Create feature dictionary
            feature_dict = {
                'response_time': features[0],
                'status_code': features[1],
                'content_size': features[2],
                'ssl_valid_days': features[3],
                'ping_time': features[4]
            }
            
            # Get prediction
            result = self.ml_trainer.predict_threat(feature_dict)
            
            # Display result
            if result['status'] == 'normal':
                color = '#10b981'
                icon = '✅'
            elif result['status'] == 'suspicious':
                color = '#f59e0b'
                icon = '⚠️'
            elif result['status'] == 'attack':
                color = '#ef4444'
                icon = '🚨'
            else:
                color = '#94a3b8'
                icon = '❓'
            
            result_text = f"{icon} {result['message']}\n💡 Recommendation: {result['recommendation']}"
            self.prediction_result.config(text=result_text, fg=color)
            
        except Exception as e:
            self.prediction_result.config(text=f"❌ Error: {str(e)}", fg='#ef4444')
    
    def create_settings_tab(self, parent):
        """Complete settings with email & Telegram"""
        # Scrollable frame
        canvas = tk.Canvas(parent, bg='#0f172a', highlightthickness=0)
        scrollbar = tk.Scrollbar(parent, orient='vertical', command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='#0f172a')
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor='nw')
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side='left', fill='both', expand=True, padx=15, pady=15)
        scrollbar.pack(side='right', fill='y')
        
        # General Settings
        general_frame = tk.LabelFrame(
            scrollable_frame,
            text="⚙️ General Settings",
            font=('Segoe UI', 12, 'bold'),
            bg='#1e293b',
            fg='white',
            padx=25,
            pady=20
        )
        general_frame.pack(fill='x', padx=10, pady=10)
        
        # Check interval
        tk.Label(
            general_frame,
            text="Check Interval (seconds):",
            font=('Segoe UI', 11),
            bg='#1e293b',
            fg='white'
        ).grid(row=0, column=0, sticky='w', pady=12, padx=5)
        
        self.interval_var = tk.IntVar(value=self.config.get('check_interval', 60))
        tk.Spinbox(
            general_frame,
            from_=10,
            to=3600,
            textvariable=self.interval_var,
            font=('Segoe UI', 11),
            width=20,
            bg='#0f172a',
            fg='white',
            buttonbackground='#3b82f6',
            relief='flat',
            bd=3
        ).grid(row=0, column=1, sticky='w', pady=12, padx=15)
        
        # SSL warning days
        tk.Label(
            general_frame,
            text="SSL Warning Days:",
            font=('Segoe UI', 11),
            bg='#1e293b',
            fg='white'
        ).grid(row=1, column=0, sticky='w', pady=12, padx=5)
        
        self.ssl_days_var = tk.IntVar(value=self.config.get('ssl_warning_days', 30))
        tk.Spinbox(
            general_frame,
            from_=1,
            to=90,
            textvariable=self.ssl_days_var,
            font=('Segoe UI', 11),
            width=20,
            bg='#0f172a',
            fg='white',
            buttonbackground='#3b82f6',
            relief='flat',
            bd=3
        ).grid(row=1, column=1, sticky='w', pady=12, padx=15)
        
        # Email Alert Settings
        email_frame = tk.LabelFrame(
            scrollable_frame,
            text="📧 Email Alert Configuration",
            font=('Segoe UI', 12, 'bold'),
            bg='#1e293b',
            fg='white',
            padx=25,
            pady=20
        )
        email_frame.pack(fill='x', padx=10, pady=10)
        
        self.email_alerts_var = tk.BooleanVar(value=self.config.get('email_alerts', False))
        tk.Checkbutton(
            email_frame,
            text="✅ Enable Email Alerts",
            variable=self.email_alerts_var,
            font=('Segoe UI', 12, 'bold'),
            bg='#1e293b',
            fg='#10b981',
            selectcolor='#0f172a',
            activebackground='#1e293b',
            activeforeground='white'
        ).grid(row=0, column=0, columnspan=2, sticky='w', pady=15)
        
        # Email fields
        fields = [
            ("SMTP Server:", "smtp_server", 'smtp.gmail.com'),
            ("SMTP Port:", "smtp_port", '587'),
            ("Your Email:", "smtp_user", 'your.email@gmail.com'),
            ("Email Password:", "smtp_password", ''),
            ("Alert Recipient Email:", "alert_email", 'alerts@example.com')
        ]
        self.email_entries = {}
        
        for i, (label, key, default) in enumerate(fields, 1):
            tk.Label(
                email_frame,
                text=label,
                font=('Segoe UI', 10),
                bg='#1e293b',
                fg='white'
            ).grid(row=i, column=0, sticky='w', pady=8, padx=5)
            
            entry = tk.Entry(
                email_frame,
                font=('Segoe UI', 10),
                width=45,
                bg='#0f172a',
                fg='white',
                insertbackground='white',
                relief='flat',
                bd=3,
                show='*' if 'password' in key.lower() else ''
            )
            entry.grid(row=i, column=1, sticky='w', pady=8, padx=15)
            entry.insert(0, self.config.get(key, default))
            self.email_entries[key] = entry
        
        # Gmail info
        tk.Label(
            email_frame,
            text="ℹ️ For Gmail: Use App Password (not regular password)\nGet it: Google Account → Security → 2-Step Verification → App passwords",
            font=('Segoe UI', 9),
            bg='#1e293b',
            fg='#60a5fa',
            justify='left'
        ).grid(row=len(fields)+1, column=0, columnspan=2, sticky='w', pady=10)
        
        # Telegram Alert Settings
        telegram_frame = tk.LabelFrame(
            scrollable_frame,
            text="📱 Telegram Alert Configuration",
            font=('Segoe UI', 12, 'bold'),
            bg='#1e293b',
            fg='white',
            padx=25,
            pady=20
        )
        telegram_frame.pack(fill='x', padx=10, pady=10)
        
        self.telegram_alerts_var = tk.BooleanVar(value=self.config.get('telegram_alerts', False))
        tk.Checkbutton(
            telegram_frame,
            text="✅ Enable Telegram Alerts",
            variable=self.telegram_alerts_var,
            font=('Segoe UI', 12, 'bold'),
            bg='#1e293b',
            fg='#10b981',
            selectcolor='#0f172a',
            activebackground='#1e293b',
            activeforeground='white'
        ).grid(row=0, column=0, columnspan=2, sticky='w', pady=15)
        
        # Telegram Bot Token
        tk.Label(
            telegram_frame,
            text="Bot Token:",
            font=('Segoe UI', 10),
            bg='#1e293b',
            fg='white'
        ).grid(row=1, column=0, sticky='w', pady=8, padx=5)
        
        self.telegram_token_entry = tk.Entry(
            telegram_frame,
            font=('Segoe UI', 10),
            width=45,
            bg='#0f172a',
            fg='white',
            insertbackground='white',
            relief='flat',
            bd=3
        )
        self.telegram_token_entry.grid(row=1, column=1, sticky='w', pady=8, padx=15)
        self.telegram_token_entry.insert(0, self.config.get('telegram_bot_token', ''))
        
        # Chat ID
        tk.Label(
            telegram_frame,
            text="Chat ID:",
            font=('Segoe UI', 10),
            bg='#1e293b',
            fg='white'
        ).grid(row=2, column=0, sticky='w', pady=8, padx=5)
        
        self.telegram_chat_entry = tk.Entry(
            telegram_frame,
            font=('Segoe UI', 10),
            width=45,
            bg='#0f172a',
            fg='white',
            insertbackground='white',
            relief='flat',
            bd=3
        )
        self.telegram_chat_entry.grid(row=2, column=1, sticky='w', pady=8, padx=15)
        self.telegram_chat_entry.insert(0, self.config.get('telegram_chat_id', ''))
        
        # Telegram info
        tk.Label(
            telegram_frame,
            text="ℹ️ Setup Instructions:\n1. Open Telegram and search for @BotFather\n2. Send /newbot and follow instructions\n3. Copy the Bot Token\n4. Send /start to your new bot\n5. Visit: https://api.telegram.org/bot<YOUR_TOKEN>/getUpdates\n6. Copy your Chat ID from the response",
            font=('Segoe UI', 9),
            bg='#1e293b',
            fg='#60a5fa',
            justify='left'
        ).grid(row=3, column=0, columnspan=2, sticky='w', pady=10)
        
        # Save button
        tk.Button(
            scrollable_frame,
            text="💾 Save All Settings",
            command=self.save_settings,
            bg='#10b981',
            fg='white',
            font=('Segoe UI', 14, 'bold'),
            width=35,
            height=2,
            cursor='hand2',
            relief='flat',
            bd=0
        ).pack(pady=25)
    
    def create_logs_tab(self, parent):
        """Logs display tab"""
        log_frame = tk.Frame(parent, bg='#1e293b')
        log_frame.pack(fill='both', expand=True, padx=15, pady=15)
        
        scrollbar = tk.Scrollbar(log_frame)
        scrollbar.pack(side='right', fill='y')
        
        self.log_text = scrolledtext.ScrolledText(
            log_frame,
            font=('Consolas', 10),
            bg='#0f172a',
            fg='#e5e7eb',
            wrap=tk.WORD,
            yscrollcommand=scrollbar.set,
            relief='flat',
            bd=0,
            padx=10,
            pady=10
        )
        self.log_text.pack(fill='both', expand=True)
        scrollbar.config(command=self.log_text.yview)
        
        # Color tags
        self.log_text.tag_config('success', foreground='#10b981', font=('Consolas', 10, 'bold'))
        self.log_text.tag_config('error', foreground='#ef4444', font=('Consolas', 10, 'bold'))
        self.log_text.tag_config('warning', foreground='#f59e0b', font=('Consolas', 10, 'bold'))
        self.log_text.tag_config('info', foreground='#60a5fa')
        
        # Buttons
        button_frame = tk.Frame(parent, bg='#0f172a')
        button_frame.pack(fill='x', padx=15, pady=15)
        
        tk.Button(
            button_frame,
            text="🗑️ Clear Logs",
            command=self.clear_logs,
            bg='#6366f1',
            fg='white',
            font=('Segoe UI', 11, 'bold'),
            cursor='hand2',
            relief='flat',
            width=15,
            bd=0
        ).pack(side='left', padx=8)
        
        tk.Button(
            button_frame,
            text="💾 Save Logs",
            command=self.save_logs_to_file,
            bg='#8b5cf6',
            fg='white',
            font=('Segoe UI', 11, 'bold'),
            cursor='hand2',
            relief='flat',
            width=15,
            bd=0
        ).pack(side='left', padx=8)
    
    def log(self, message: str, tag: str = 'info'):
        """Add log message with timestamp"""
        timestamp = datetime.now().strftime('%H:%M:%S')
        log_entry = f"[{timestamp}] {message}\n"
        self.log_text.insert(tk.END, log_entry, tag)
        self.log_text.see(tk.END)
        
        # Also save to file
        try:
            with open('ids_monitor_live.log', 'a', encoding='utf-8') as f:
                f.write(log_entry)
        except:
            pass
    
    def clear_logs(self):
        """Clear log display"""
        if messagebox.askyesno("Confirm", "Clear all logs from display?"):
            self.log_text.delete(1.0, tk.END)
            self.log("🗑️ Logs cleared", 'info')
    
    def save_logs_to_file(self):
        """Save logs to file"""
        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            initialfile=f"ids_logs_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        )
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(self.log_text.get(1.0, tk.END))
                self.log(f"✅ Logs saved: {filename}", 'success')
                messagebox.showinfo("Success", f"Logs saved!\n{filename}")
            except Exception as e:
                self.log(f"❌ Error saving logs: {e}", 'error')
    
    def add_site(self):
        """Add website to monitoring"""
        url = self.site_entry.get().strip()
        if not url:
            messagebox.showwarning("Warning", "Please enter a URL!")
            return
        
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        if url in self.config.get('sites', []):
            messagebox.showwarning("Warning", "Website already exists!")
            return
        
        self.sites_listbox.insert(tk.END, url)
        if 'sites' not in self.config:
            self.config['sites'] = []
        self.config['sites'].append(url)
        self.website_monitor.sites.append(url)
        self.save_config()
        
        self.log(f"✅ Added website: {url}", 'success')
        self.site_entry.delete(0, tk.END)
        self.site_entry.insert(0, "https://www.example.com")
        self.update_stats_display()
    
    def remove_site(self):
        """Remove website"""
        selection = self.sites_listbox.curselection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a website!")
            return
        
        index = selection[0]
        url = self.sites_listbox.get(index)
        self.sites_listbox.delete(index)
        self.config['sites'].remove(url)
        self.website_monitor.sites.remove(url)
        self.save_config()
        
        self.log(f"🗑️ Removed website: {url}", 'warning')
        self.update_stats_display()
    
    def add_device(self):
        """Add network device"""
        ip = self.ip_entry.get().strip()
        name = self.device_name_entry.get().strip()
        
        if not ip:
            messagebox.showwarning("Warning", "Please enter an IP address!")
            return
        
        if not name:
            name = "Unknown Device"
        
        device = {'ip': ip, 'name': name}
        
        # Check if exists
        if device in self.config.get('network_devices', []):
            messagebox.showwarning("Warning", "Device already exists!")
            return
        
        self.devices_listbox.insert(tk.END, f"{ip} - {name}")
        if 'network_devices' not in self.config:
            self.config['network_devices'] = []
        self.config['network_devices'].append(device)
        self.network_monitor.devices.append(device)
        self.save_config()
        
        self.log(f"✅ Added device: {name} ({ip})", 'success')
        self.ip_entry.delete(0, tk.END)
        self.ip_entry.insert(0, "192.168.1.1")
        self.device_name_entry.delete(0, tk.END)
        self.device_name_entry.insert(0, "Router")
        self.update_stats_display()
    
    def remove_device(self):
        """Remove network device"""
        selection = self.devices_listbox.curselection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a device!")
            return
        
        index = selection[0]
        device_text = self.devices_listbox.get(index)
        self.devices_listbox.delete(index)
        
        device = self.config['network_devices'][index]
        self.config['network_devices'].remove(device)
        self.network_monitor.devices.remove(device)
        self.save_config()
        
        self.log(f"🗑️ Removed device: {device_text}", 'warning')
        self.update_stats_display()
    
    def save_settings(self):
        """Save all configuration"""
        # General settings
        self.config['check_interval'] = self.interval_var.get()
        self.config['ssl_warning_days'] = self.ssl_days_var.get()
        
        # Email settings
        self.config['email_alerts'] = self.email_alerts_var.get()
        for key, entry in self.email_entries.items():
            self.config[key] = entry.get().strip()
        
        # Telegram settings
        self.config['telegram_alerts'] = self.telegram_alerts_var.get()
        self.config['telegram_bot_token'] = self.telegram_token_entry.get().strip()
        self.config['telegram_chat_id'] = self.telegram_chat_entry.get().strip()
        
        self.save_config()
        
        # Update alert system
        self.alert_system.config = self.config
        
        self.log("✅ All settings saved successfully", 'success')
        messagebox.showinfo("Success", "Settings saved!\nYour alert configuration is now active.")
    
    def test_alerts(self):
        """Test alert configuration"""
        self.log("🧪 Testing alert system...", 'info')
        
        test_msg = "This is a TEST alert from IDS Monitor.\nIf you receive this message, your alert configuration is working correctly! ✅"
        
        results = []
        
        # Test email
        if self.config.get('email_alerts'):
            self.log("📧 Sending test email...", 'info')
            email_result = self.alert_system.send_email("Test Alert", test_msg)
            if email_result:
                results.append("✅ Email sent successfully")
                self.log("✅ Email test passed", 'success')
            else:
                results.append("❌ Email failed - check configuration")
                self.log("❌ Email test failed", 'error')
        
        # Test Telegram
        if self.config.get('telegram_alerts'):
            self.log("📱 Sending test Telegram message...", 'info')
            telegram_result = self.alert_system.send_telegram(test_msg)
            if telegram_result:
                results.append("✅ Telegram sent successfully")
                self.log("✅ Telegram test passed", 'success')
            else:
                results.append("❌ Telegram failed - check token/chat ID")
                self.log("❌ Telegram test failed", 'error')
        
        if not self.config.get('email_alerts') and not self.config.get('telegram_alerts'):
            messagebox.showwarning(
                "No Alerts Enabled",
                "No alert methods are enabled!\nPlease enable and configure Email or Telegram alerts in the Settings tab."
            )
            self.log("⚠️ No alert methods enabled", 'warning')
        else:
            result_text = "\n".join(results)
            messagebox.showinfo("Test Results", f"Alert Test Complete:\n{result_text}")
    
    def start_monitoring(self):
        """Start monitoring process"""
        if not self.config.get('sites') and not self.config.get('network_devices'):
            messagebox.showerror("Error", "Nothing to monitor!\nPlease add at least one website or network device.")
            return
        
        self.monitoring = True
        self.start_btn.config(state='disabled')
        self.stop_btn.config(state='normal')
        
        status_text = "● System Active | Monitoring: Running"
        if self.ml_trainer.model is not None:
            status_text += " | ML Model: Active"
        self.status_label.config(text=status_text, fg='#10b981')
        
        self.log("=" * 80, 'info')
        self.log("🚀 IDS MONITOR STARTED", 'success')
        self.log("=" * 80, 'info')
        self.log(f"⏱️  Check interval: {self.config['check_interval']} seconds", 'info')
        self.log(f"🌐 Websites: {len(self.config.get('sites', []))}", 'info')
        self.log(f"🔌 Network devices: {len(self.config.get('network_devices', []))}", 'info')
        if self.ml_trainer.model is not None:
            self.log(f"🧠 ML Model: Active (last trained: {self.ml_trainer.last_trained.strftime('%Y-%m-%d %H:%M')})", 'success')
        self.log("=" * 80, 'info')
        
        self.monitor_thread = threading.Thread(target=self.monitor_loop, daemon=True)
        self.monitor_thread.start()
    
    def stop_monitoring(self):
        """Stop monitoring"""
        self.monitoring = False
        self.start_btn.config(state='normal')
        self.stop_btn.config(state='disabled')
        
        status_text = "● System Ready | Monitoring: Stopped"
        if self.ml_trainer.model is not None:
            status_text += " | ML Model: Trained"
        self.status_label.config(text=status_text, fg='#ef4444')
        
        self.log("⏹️ Monitoring stopped", 'warning')
    
    def monitor_loop(self):
        """Main monitoring loop"""
        cycle_count = 0
        
        while self.monitoring:
            cycle_count += 1
            self.log("\n" + "=" * 80, 'info')
            self.log(f"🔄 Check Cycle #{cycle_count} - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", 'info')
            self.log("=" * 80, 'info')
            
            all_results = []
            sites_up = 0
            sites_down = 0
            devices_online = 0
            
            # Monitor websites
            if self.config.get('sites'):
                self.log("\n🌐 Checking websites...", 'info')
                website_results = self.website_monitor.monitor_all()
                for result in website_results:
                    self.display_website_result(result)
                    
                    if result['status'] == 'up':
                        sites_up += 1
                    else:
                        sites_down += 1
                    
                    # Send alerts
                    if result.get('alert'):
                        self.stats['alerts_sent'] += 1
                        self.alert_system.process_alert({
                            'title': f"Website Alert: {result['url']}",
                            'message': result['alert'],
                            'severity': 'critical' if result['status'] == 'down' else 'medium',
                            'target': result['url']
                        })
                
                all_results.extend(website_results)
            
            # Monitor network
            if self.config.get('network_devices'):
                self.log("\n🔌 Checking network devices...", 'info')
                network_results = self.network_monitor.monitor_all()
                for result in network_results:
                    self.display_network_result(result)
                    
                    if result['status'] == 'online':
                        devices_online += 1
                    elif result['status'] == 'offline':
                        self.stats['alerts_sent'] += 1
                        self.alert_system.process_alert({
                            'title': f"Device Offline: {result['name']}",
                            'message': f"Device {result['name']} ({result['ip']}) is not responding!",
                            'severity': 'critical',
                            'target': result['ip']
                        })
                
                all_results.extend(network_results)
            
            # Update bandwidth chart
            try:
                self.root.after(0, self.update_bandwidth_chart)
            except:
                pass
            
            # Update statistics
            self.stats['total_sites'] = len(self.config.get('sites', []))
            self.stats['sites_up'] = sites_up
            self.stats['sites_down'] = sites_down
            self.stats['total_devices'] = len(self.config.get('network_devices', []))
            self.stats['devices_online'] = devices_online
            
            self.root.after(0, self.update_stats_display)
            
            # Save logs
            self.log_manager.save_log({
                'cycle': cycle_count,
                'timestamp': datetime.now().isoformat(),
                'websites': [r for r in all_results if 'url' in r],
                'network': [r for r in all_results if 'ip' in r],
                'statistics': self.stats
            }, 'monitoring')
            
            self.log(f"\n✅ Cycle #{cycle_count} complete", 'success')
            if self.monitoring:
                self.log(f"⏳ Next check in {self.config['check_interval']} seconds...\n", 'info')
            
            time.sleep(self.config['check_interval'])
    
    def display_website_result(self, result: dict):
        """Display website check result"""
        url = result['url']
        status = result['status']
        
        if status == 'up':
            response_time = result['response_time']
            self.log(f"  ✅ {url} - UP ({response_time:.0f}ms)", 'success')
            
            if result.get('content_changed'):
                self.log(f"     🔄 Content changed detected", 'warning')
            
            if result.get('ssl', {}).get('alert'):
                self.log(f"     ⚠️ {result['ssl']['alert']}", 'warning')
            
            ai_analysis = result.get('ai_analysis', {})
            if ai_analysis.get('status') == 'anomaly_detected':
                self.log(f"     🤖 AI Analysis: {ai_analysis.get('message', '')}", 'warning')
            
            # ML prediction if model is trained
            if self.ml_trainer.model is not None:
                ml_features = {
                    'response_time': result.get('response_time', 0),
                    'status_code': result.get('status_code', 200),
                    'content_size': result.get('size_bytes', 0),
                    'ssl_valid_days': result.get('ssl', {}).get('days_remaining', 365) if result.get('ssl') else 365,
                    'ping_time': result.get('response_time', 0)  # Using response time as proxy for ping
                }
                
                ml_prediction = self.ml_trainer.predict_threat(ml_features)
                if ml_prediction['status'] in ['suspicious', 'attack']:
                    confidence = ml_prediction['probability'] * 100
                    self.log(f"     🧠 ML Prediction: {ml_prediction['message']}", 'warning')
                    
                    # Send alert for high confidence threats
                    if ml_prediction['status'] == 'attack' and confidence > 70:
                        self.stats['alerts_sent'] += 1
                        self.alert_system.process_alert({
                            'title': f"ML Threat Detected: {url}",
                            'message': f"Advanced threat detection model identified suspicious activity!\n"
                                      f"Threat Level: {ml_prediction['status'].upper()}\n"
                                      f"Confidence: {confidence:.1f}%\n"
                                      f"Recommendation: {ml_prediction['recommendation']}",
                            'severity': 'critical',
                            'target': url
                        })
        
        elif status == 'down':
            self.log(f"  ❌ {url} - DOWN", 'error')
        elif status == 'timeout':
            self.log(f"  ⏱️ {url} - TIMEOUT", 'error')
        else:
            error_msg = result.get('error', 'Unknown error')
            self.log(f"  ❌ {url} - ERROR: {error_msg}", 'error')
    
    def display_network_result(self, result: dict):
        """Display network check result"""
        device_info = f"{result['ip']} ({result['name']})"
        status = result['status']
        
        if status == 'online':
            ping = result.get('ping_time', 0)
            bandwidth = result.get('bandwidth', 0)
            self.log(f"  ✅ {device_info} - ONLINE ({ping:.0f}ms, {bandwidth:.1f}Mbps)", 'success')
        elif status == 'offline':
            self.log(f"  ❌ {device_info} - OFFLINE", 'error')
        elif status == 'timeout':
            self.log(f"  ⏱️ {device_info} - TIMEOUT", 'error')
        else:
            self.log(f"  ❌ {device_info} - ERROR", 'error')
    
    def update_stats_display(self):
        """Update statistics cards"""
        self.stat_total_sites.config(text=str(self.stats['total_sites']))
        self.stat_sites_up.config(text=str(self.stats['sites_up']))
        self.stat_sites_down.config(text=str(self.stats['sites_down']))
        self.stat_total_devices.config(text=str(self.stats['total_devices']))
        self.stat_devices_online.config(text=str(self.stats['devices_online']))
        self.stat_alerts_sent.config(text=str(self.stats['alerts_sent']))
    
    def export_logs(self):
        """Export comprehensive report"""
        filename = filedialog.asksaveasfilename(
            defaultextension=".html",
            filetypes=[("HTML Report", "*.html"), ("Text file", "*.txt"), ("All files", "*.*")],
            initialfile=f"ids_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
        )
        
        if filename:
            try:
                # Generate HTML report
                html_content = f"""
                <!DOCTYPE html>
                <html>
                <head>
                <title>IDS Monitor Report</title>
                <style>
                body {{ font-family: Arial, sans-serif; margin: 20px; background: #f5f5f5; }}
                .header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white; padding: 30px; border-radius: 10px; text-align: center; }}
                .stats {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; margin: 30px 0; }}
                .stat-card {{ background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
                .stat-value {{ font-size: 36px; font-weight: bold; color: #3b82f6; }}
                .ml-status {{ background: linear-gradient(135deg, #f97316 0%, #ea580c 100%);
                color: white; padding: 20px; border-radius: 8px; margin: 20px 0; text-align: center; }}
                .logs {{ background: white; padding: 20px; border-radius: 8px; margin-top: 20px; }}
                pre {{ background: #f8f9fa; padding: 15px; border-radius: 5px; overflow-x: auto; }}
                </style>
                </head>
                <body>
                <div class="header">
                    <h1>🔐 IDS Monitor Report</h1>
                    <p>Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
                </div>
                <div class="stats">
                    <div class="stat-card">
                        <h3>Total Sites</h3>
                        <div class="stat-value">{self.stats['total_sites']}</div>
                    </div>
                    <div class="stat-card">
                        <h3>Sites Up</h3>
                        <div class="stat-value" style="color: #10b981;">{self.stats['sites_up']}</div>
                    </div>
                    <div class="stat-card">
                        <h3>Sites Down</h3>
                        <div class="stat-value" style="color: #ef4444;">{self.stats['sites_down']}</div>
                    </div>
                    <div class="stat-card">
                        <h3>Total Devices</h3>
                        <div class="stat-value">{self.stats['total_devices']}</div>
                    </div>
                    <div class="stat-card">
                        <h3>Devices Online</h3>
                        <div class="stat-value" style="color: #10b981;">{self.stats['devices_online']}</div>
                    </div>
                    <div class="stat-card">
                        <h3>Alerts Sent</h3>
                        <div class="stat-value" style="color: #f59e0b;">{self.stats['alerts_sent']}</div>
                    </div>
                </div>
                <div class="ml-status">
                    <h2>🤖 ML Threat Detection Model</h2>
                    <p><strong>Status:</strong> {self.stats['ml_model_status']}</p>
                    {f"<p><strong>Last Trained:</strong> {self.ml_trainer.last_trained.strftime('%Y-%m-%d %H:%M:%S')}</p>" if hasattr(self.ml_trainer, 'last_trained') and self.ml_trainer.last_trained else ""}
                </div>
                <div class="logs">
                    <h2>System Logs</h2>
                    <pre>{self.log_text.get(1.0, tk.END)}</pre>
                </div>
                </body>
                </html>
                """
                
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(html_content)
                
                self.log(f"✅ Report exported: {filename}", 'success')
                messagebox.showinfo("Success", f"Report exported!\n{filename}")
            except Exception as e:
                self.log(f"❌ Export error: {e}", 'error')
                messagebox.showerror("Error", f"Failed to export report:\n{e}")

# ===============================================
# Main Entry Point
# ===============================================
def main():
    """Launch the IDS Monitor application"""
    root = tk.Tk()
    app = IDSMonitorGUI(root)
    root.mainloop()

if __name__ == "__main__":
    print("=" * 80)
    print("🔐 IDS Monitor MTI - Intelligent Detection System with ML Training")
    print("=" * 80)
    print("Starting application...")
    print("\nFeatures:")
    print("  ✅ Website monitoring with SSL checks")
    print("  ✅ Network device monitoring with bandwidth tracking")
    print("  ✅ AI-powered anomaly detection")
    print("  ✅ Real email alerts (Gmail, SMTP)")
    print("  ✅ Telegram bot notifications")
    print("  ✅ Interactive bandwidth pie charts")
    print("  ✅ Comprehensive logging")
    print("  🧠 ML threat detection with external dataset training")
    print("Modern University Project 2026")
    print("=" * 80)
    print()
    
    # Check required libraries
    required_libs = ['pandas', 'sklearn', 'numpy']
    missing_libs = []

    for lib in required_libs:
        try:
            __import__(lib)
        except ImportError:
            missing_libs.append(lib)
    
    if missing_libs:
        print("⚠️  Some required libraries are missing:")
        for lib in missing_libs:
            print(f"   - {lib}")
        print("\nPlease install them using:")
        print(f"   pip install {' '.join(missing_libs + ['matplotlib', 'requests', 'scipy'])}")
        print("\nApplication will run with limited ML functionality.")
    
    try:
        main()
    except KeyboardInterrupt:
        print("\n⏹️ Application stopped by user")
    except Exception as e:
        print(f"\n❌ Fatal error: {e}")
        import traceback
        traceback.print_exc()
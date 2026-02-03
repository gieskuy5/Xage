import requests
import re
from colorama import Fore, Style, init
from urllib.parse import parse_qs, urlparse
import time
import os
import random


# Initialize colorama
init(autoreset=True)

class XAGEBot:
    def __init__(self):
        self.base_url = "https://xage.app"
        self.session = requests.Session()
        self.session.headers.update({
            "accept": "*/*",
            "accept-language": "en-US,en;q=0.9",
            "cache-control": "no-cache",
            "pragma": "no-cache",
            "sec-ch-ua": '"Not(A:Brand";v="8", "Chromium";v="144", "Microsoft Edge";v="144"',
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": '"Windows"',
            "sec-fetch-dest": "empty",
            "sec-fetch-mode": "cors",
            "sec-fetch-site": "same-origin"
        })
        self.current_fingerprint = None
        
    def generate_fingerprint(self):
        """Generate random browser fingerprint"""
        # Generate random fingerprint silently
        chrome_version = random.randint(120, 130)
        edge_version = chrome_version
        webkit_version = 537 + random.randint(30, 40)
        
        # Random Windows version
        windows_versions = ["10.0", "11.0"]
        windows_version = random.choice(windows_versions)
        
        # Random platform
        platforms = ["Windows", "Win64"]
        platform = random.choice(platforms)
        
        # Generate User-Agent
        user_agent = f"Mozilla/5.0 (Windows NT {windows_version}; Win64; x64) AppleWebKit/{webkit_version}.36 (KHTML, like Gecko) Chrome/{chrome_version}.0.0.0 Safari/{webkit_version}.36 Edg/{edge_version}.0.0.0"
        
        # Random screen resolution
        resolutions = [
            "1920x1080", "2560x1440", "1366x768", "1536x864", 
            "1440x900", "1680x1050", "1600x900", "3840x2160"
        ]
        resolution = random.choice(resolutions)
        
        # Random language preferences
        languages = [
            "en-US,en;q=0.9",
            "en-US,en;q=0.9,id;q=0.8",
            "en-GB,en;q=0.9,en-US;q=0.8",
            "en-US,en;q=0.9,es;q=0.8"
        ]
        accept_language = random.choice(languages)
        
        fingerprint = {
            "user_agent": user_agent,
            "platform": platform,
            "chrome_version": str(chrome_version),
            "edge_version": str(edge_version),
            "accept_language": accept_language,
            "resolution": resolution,
            "sec_ch_ua": f'"Not(A:Brand";v="8", "Chromium";v="{chrome_version}", "Microsoft Edge";v="{edge_version}"',
            "sec_ch_ua_platform": f'"{platform}"'
        }
        
        self.current_fingerprint = fingerprint
        # Fingerprint generated silently
        return fingerprint
    
    def update_session_headers(self):
        """Update session headers with current fingerprint"""
        if not self.current_fingerprint:
            self.generate_fingerprint()
        
        self.session.headers.update({
            "accept": "*/*",
            "accept-language": self.current_fingerprint["accept_language"],
            "cache-control": "no-cache",
            "pragma": "no-cache",
            "sec-ch-ua": self.current_fingerprint["sec_ch_ua"],
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": self.current_fingerprint["sec_ch_ua_platform"],
            "sec-fetch-dest": "empty",
            "sec-fetch-mode": "cors",
            "sec-fetch-site": "same-origin",
            "user-agent": self.current_fingerprint["user_agent"]
        })
        
    def log(self, message, level="INFO"):
        """Print colored log messages"""
        colors = {
            "INFO": Fore.CYAN,
            "SUCCESS": Fore.GREEN,
            "ERROR": Fore.RED,
            "WARNING": Fore.YELLOW
        }
        color = colors.get(level, Fore.WHITE)
        print(f"{color}[{level}] {message}{Style.RESET_ALL}")

    def read_auth_file(self, filepath="auth.txt"):
        """Read authentication tokens from file"""
        auth_data = []
        
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                for line_num, line in enumerate(f, 1):
                    line = line.strip()
                    if not line:
                        continue
                    
                    # Support both formats: auth_token|ct0 and auth_token:ct0
                    if '|' in line:
                        parts = line.split('|')
                    elif ':' in line:
                        parts = line.split(':')
                    else:
                        continue
                    
                    if len(parts) >= 2:
                        auth_token = parts[0].strip()
                        ct0 = parts[1].strip()
                        auth_data.append({
                            'auth_token': auth_token,
                            'ct0': ct0,
                            'line': line_num
                        })
            
            self.log(f"Loaded {len(auth_data)} accounts from {filepath}", "SUCCESS")
            return auth_data
        
        except FileNotFoundError:
            self.log(f"File {filepath} not found!", "ERROR")
            return []
        except Exception as e:
            self.log(f"Error reading file: {str(e)}", "ERROR")
            return []

    def store_referral(self, ref_code):
        """Store referral code"""
        try:
            # Store referral code silently
            response = self.session.post(
                f"{self.base_url}/api/referral/store",
                json={"code": ref_code},
                headers={
                    "content-type": "application/json"
                }
            )
            
            if response.status_code == 200:
                return True
            else:
                self.log(f"Failed to store referral code: {response.status_code}", "WARNING")
                return False
                
        except Exception as e:
            self.log(f"Error storing referral code: {str(e)}", "ERROR")
            return False

    def get_oauth_token(self):
        """Initiate Twitter OAuth flow and get oauth_token"""
        try:
            response = self.session.get(
                f"{self.base_url}/api/auth/twitter",
                headers={
                    "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
                    "sec-fetch-dest": "document",
                    "sec-fetch-mode": "navigate",
                    "sec-fetch-site": "same-origin",
                    "sec-fetch-user": "?1",
                    "upgrade-insecure-requests": "1"
                },
                allow_redirects=True
            )
            
            # Extract oauth_token from redirect URL
            if 'oauth_token=' in response.url:
                parsed = urlparse(response.url)
                params = parse_qs(parsed.query)
                oauth_token = params.get('oauth_token', [None])[0]
                
                if oauth_token:
                    return oauth_token
            
            # Try to extract from response text
            match = re.search(r'oauth_token=([^&"\']+)', response.text)
            if match:
                oauth_token = match.group(1)
                return oauth_token
            
            self.log("Failed to get OAuth token", "ERROR")
            return None
            
        except Exception as e:
            self.log(f"Error getting OAuth token: {str(e)}", "ERROR")
            return None

    def authorize_twitter(self, oauth_token, auth_token, ct0):
        """Authorize Twitter OAuth with user credentials"""
        try:
            # Create Twitter session with cookies
            twitter_session = requests.Session()
            twitter_session.cookies.set('auth_token', auth_token, domain='.x.com')
            twitter_session.cookies.set('auth_token', auth_token, domain='.twitter.com')
            twitter_session.cookies.set('ct0', ct0, domain='.x.com')
            twitter_session.cookies.set('ct0', ct0, domain='.twitter.com')
            
            # Get authorization page to extract authenticity_token
            auth_url = f"https://api.x.com/oauth/authorize?oauth_token={oauth_token}"
            
            response = twitter_session.get(
                auth_url,
                headers={
                    "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
                    "accept-language": "en-US,en;q=0.9",
                    "cache-control": "no-cache",
                    "pragma": "no-cache",
                    "sec-fetch-dest": "document",
                    "sec-fetch-mode": "navigate",
                    "sec-fetch-site": "cross-site",
                    "upgrade-insecure-requests": "1",
                    "user-agent": self.current_fingerprint["user_agent"] if self.current_fingerprint else "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
                },
                allow_redirects=True,
                timeout=30
            )
            
            # Check if already authorized (redirected directly to callback)
            if 'oauth_verifier=' in response.url:
                parsed = urlparse(response.url)
                params = parse_qs(parsed.query)
                oauth_verifier = params.get('oauth_verifier', [None])[0]
                
                if oauth_verifier:
                    return oauth_verifier
            
            # Try multiple patterns for authenticity_token
            patterns = [
                r'authenticity_token"\s*value="([^"]+)"',
                r'authenticity_token["\s:=]+([a-f0-9]{40,})',
                r'<input[^>]*name="authenticity_token"[^>]*value="([^"]+)"',
                r'"authenticity_token":"([^"]+)"',
                r'name="authenticity_token"\s+value="([^"]+)"'
            ]
            
            authenticity_token = None
            for pattern in patterns:
                match = re.search(pattern, response.text, re.IGNORECASE)
                if match:
                    authenticity_token = match.group(1)
                    break
            
            if not authenticity_token:
                self.log("Failed to extract authenticity_token", "ERROR")
                self.log(f"Response URL: {response.url}", "ERROR")
                # Save response for debugging
                with open('twitter_response_debug.html', 'w', encoding='utf-8') as f:
                    f.write(response.text)
                self.log("Saved response to twitter_response_debug.html for inspection", "WARNING")
                return None
            
            # Authorize the app
            authorize_response = twitter_session.post(
                "https://x.com/oauth/authorize",
                headers={
                    "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
                    "accept-language": "en-US,en;q=0.9",
                    "cache-control": "no-cache",
                    "content-type": "application/x-www-form-urlencoded",
                    "origin": "https://x.com",
                    "pragma": "no-cache",
                    "referer": auth_url,
                    "sec-fetch-dest": "document",
                    "sec-fetch-mode": "navigate",
                    "sec-fetch-site": "same-site",
                    "sec-fetch-user": "?1",
                    "upgrade-insecure-requests": "1",
                    "user-agent": self.current_fingerprint["user_agent"] if self.current_fingerprint else "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
                },
                data={
                    "authenticity_token": authenticity_token,
                    "oauth_token": oauth_token,
                    "authorize": "Authorize"
                },
                allow_redirects=False,  # Don't follow redirects automatically
                timeout=30
            )
            
            # Check for redirect in Location header
            if authorize_response.status_code in [301, 302, 303, 307, 308]:
                redirect_url = authorize_response.headers.get('Location', '')
                
                if 'oauth_verifier=' in redirect_url:
                    parsed = urlparse(redirect_url)
                    params = parse_qs(parsed.query)
                    oauth_verifier = params.get('oauth_verifier', [None])[0]
                    
                    if oauth_verifier:
                        return oauth_verifier
            
            # Extract oauth_verifier from final URL
            if 'oauth_verifier=' in authorize_response.url:
                parsed = urlparse(authorize_response.url)
                params = parse_qs(parsed.query)
                oauth_verifier = params.get('oauth_verifier', [None])[0]
                
                if oauth_verifier:
                    return oauth_verifier
            
            # Try to extract from response body
            verifier_match = re.search(r'oauth_verifier=([^&"\s]+)', authorize_response.text)
            if verifier_match:
                oauth_verifier = verifier_match.group(1)
                return oauth_verifier
            
            self.log("Failed to get OAuth verifier from redirect", "ERROR")
            self.log(f"Final URL: {authorize_response.url}", "ERROR")
            return None
            
        except requests.exceptions.Timeout:
            self.log("Request timeout! Twitter might be slow or blocking the request", "ERROR")
            return None
        except Exception as e:
            self.log(f"Error authorizing Twitter: {str(e)}", "ERROR")
            return None

    def complete_callback(self, oauth_token, oauth_verifier):
        """Complete OAuth callback to XAGE"""
        try:
            response = self.session.get(
                f"{self.base_url}/api/auth/twitter/callback",
                params={
                    "oauth_token": oauth_token,
                    "oauth_verifier": oauth_verifier
                },
                headers={
                    "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
                    "sec-fetch-dest": "document",
                    "sec-fetch-mode": "navigate",
                    "sec-fetch-site": "cross-site",
                    "upgrade-insecure-requests": "1"
                },
                allow_redirects=True
            )
            
            if response.status_code == 200:
                return True
            else:
                self.log(f"OAuth callback failed: {response.status_code}", "ERROR")
                return False
                
        except Exception as e:
            self.log(f"Error completing callback: {str(e)}", "ERROR")
            return False

    def get_user_info(self):
        """Get current user information"""
        try:
            response = self.session.get(
                f"{self.base_url}/api/auth/me"
            )
            
            if response.status_code == 200:
                data = response.json()
                if data.get('success') and data.get('user'):
                    user = data['user']
                    print(f"{Fore.GREEN}├─ @{user.get('xHandle')} | {user.get('xName')}{Style.RESET_ALL}")
                    print(f"{Fore.CYAN}├─ Points: {user.get('points'):,} | Ref: {user.get('referralCode')} | Age: {user.get('accountAge')}d{Style.RESET_ALL}")
                    return user
                else:
                    self.log("Not logged in yet", "WARNING")
                    return None
            else:
                self.log(f"Failed to get user info: {response.status_code}", "ERROR")
                return None
                
        except Exception as e:
            self.log(f"Error getting user info: {str(e)}", "ERROR")
            return None

    def get_tasks(self):
        """Get list of available tasks"""
        try:
            response = self.session.get(f"{self.base_url}/api/tasks")
            
            if response.status_code == 200:
                data = response.json()
                if data.get('success') and data.get('tasks'):
                    tasks = data['tasks']
                    incomplete_tasks = [t for t in tasks if not t.get('completed')]
                    self.log(f"Found {len(incomplete_tasks)} tasks to complete", "INFO")
                    return incomplete_tasks
                else:
                    self.log("No tasks found or already completed all tasks", "WARNING")
                    return []
            else:
                self.log(f"Failed to get tasks: {response.status_code}", "ERROR")
                return []
                
        except Exception as e:
            self.log(f"Error getting tasks: {str(e)}", "ERROR")
            return []

    def complete_task(self, task_id, task_name):
        """Complete a specific task"""
        try:
            response = self.session.post(
                f"{self.base_url}/api/tasks/{task_id}/complete",
                headers={
                    "content-type": "application/json"
                }
            )
            
            if response.status_code == 200:
                data = response.json()
                if data.get('success'):
                    points_awarded = data.get('pointsAwarded', 0)
                    new_total = data.get('newTotal', 0)
                    
                    print(f"{Fore.GREEN}  └─ ✓ +{points_awarded} pts → {new_total:,} total{Style.RESET_ALL}")
                    return True
                else:
                    self.log(f"Task completion failed: {data}", "ERROR")
                    return False
            else:
                self.log(f"Failed to complete task: {response.status_code} - {response.text}", "ERROR")
                return False
                
        except Exception as e:
            self.log(f"Error completing task: {str(e)}", "ERROR")
            return False

    def process_tasks(self):
        """Process all available tasks"""
        tasks = self.get_tasks()
        
        if not tasks:
            self.log("No tasks to process", "INFO")
            return 0
        
        completed_count = 0
        
        for idx, task in enumerate(tasks, 1):
            task_id = task.get('id')
            task_name = task.get('name', 'Unknown')
            task_type = task.get('type', 'unknown')
            task_points = task.get('points', 0)
            
            print(f"{Fore.CYAN}├─ [{idx}/{len(tasks)}] {task_name[:50]}...{Style.RESET_ALL}" if len(task_name) > 50 else f"{Fore.CYAN}├─ [{idx}/{len(tasks)}] {task_name}{Style.RESET_ALL}")
            
            # Try to complete task with retry logic
            max_retries = 3
            retry_delay = 5  # Start with 5 seconds
            
            for attempt in range(max_retries):
                if self.complete_task(task_id, task_name):
                    completed_count += 1
                    # Random delay between 20-25 seconds
                    delay = random.randint(20, 25)
                    time.sleep(delay)
                    break
                else:
                    if attempt < max_retries - 1:
                        print(f"{Fore.YELLOW}  └─ Retry {attempt + 1}/{max_retries - 1} in {retry_delay}s...{Style.RESET_ALL}")
                        time.sleep(retry_delay)
                        retry_delay *= 2  # Exponential backoff
                    else:
                        print(f"{Fore.RED}  └─ ✗ Failed after {max_retries} attempts{Style.RESET_ALL}")
        
        return completed_count



    def login_with_twitter(self, auth_token, ct0, ref_code=None):
        """Complete login flow with Twitter credentials"""
        try:
            # Generate unique fingerprint for this account
            self.generate_fingerprint()
            self.update_session_headers()
            
            # Store referral code if provided
            if ref_code:
                self.store_referral(ref_code)
            
            # Get OAuth token
            oauth_token = self.get_oauth_token()
            if not oauth_token:
                return False
            
            # Authorize with Twitter
            oauth_verifier = self.authorize_twitter(oauth_token, auth_token, ct0)
            if not oauth_verifier:
                return False
            
            # Complete callback
            if not self.complete_callback(oauth_token, oauth_verifier):
                return False
            
            # Get and display user info
            time.sleep(1)
            user = self.get_user_info()
            
            if user:
                # Process tasks after successful login
                print(f"{Fore.CYAN}└─ Processing tasks...{Style.RESET_ALL}")
                completed = self.process_tasks()
                print(f"{Fore.GREEN}└─ Completed {completed}/{completed} tasks ✓{Style.RESET_ALL}")
                
                # Get updated user info
                print(f"{Fore.CYAN}\n┌─ Final Status:{Style.RESET_ALL}")
                updated_user = self.get_user_info()
                return True
            
            return False
            
        except Exception as e:
            self.log(f"Login failed: {str(e)}", "ERROR")
            return False

def main():
    print(f"{Fore.YELLOW}    __ __   ____   ____    ___ ")
    print(f"{Fore.YELLOW}   |  |  | /    | /    |  /  _]")
    print(f"{Fore.YELLOW}   |  |  ||  o  ||   __| /  [_ ")
    print(f"{Fore.YELLOW}   |_   _||     ||  |  ||    _]")
    print(f"{Fore.YELLOW}   |     ||  _  ||  |_ ||   [_ ")
    print(f"{Fore.YELLOW}   |  |  ||  |  ||     ||     |")
    print(f"{Fore.YELLOW}   |__|__||__|__||___,_||_____|")
    print()
    print(f"{Fore.WHITE}     https://t.me/MDFKOfficial")
    print(f"{Style.RESET_ALL}")
    
    bot = XAGEBot()
    
    # Ask for referral code
    ref_code = input(f"{Fore.CYAN}Masukkan referral code: {Style.RESET_ALL}").strip()
    if not ref_code:
        bot.log("No referral code provided, accounts will be registered without referral", "WARNING")
        ref_code = None
    
    # Configuration
    auth_file = "auth.txt"  # Change this to your auth file path if needed
    
    print()
    if ref_code:
        bot.log(f"Using referral code: {ref_code}", "INFO")
    bot.log(f"Using auth file: {auth_file}", "INFO")
    print()
    
    accounts = bot.read_auth_file(auth_file)
    
    if not accounts:
        bot.log("No accounts found in auth file!", "ERROR")
        return
    
    # Process each account
    success_count = 0
    fail_count = 0
    
    for idx, account in enumerate(accounts, 1):
        print(f"\n{Fore.MAGENTA}{'=' * 60}")
        print(f"{Fore.MAGENTA}Processing Account #{idx} (Line {account['line']})")
        print(f"{Fore.MAGENTA}{'=' * 60}{Style.RESET_ALL}\n")
        
        if bot.login_with_twitter(account['auth_token'], account['ct0'], ref_code):
            success_count += 1
            bot.log(f"Account #{idx} processed successfully!", "SUCCESS")
        else:
            fail_count += 1
            bot.log(f"Account #{idx} failed to process", "ERROR")
        
        # Wait between accounts
        if idx < len(accounts):
            bot.log("Waiting 3 seconds before next account...", "INFO")
            time.sleep(3)
    
    # Final summary
    print(f"\n{Fore.CYAN}{'=' * 60}")
    print(f"{Fore.CYAN}FINAL SUMMARY")
    print(f"{Fore.CYAN}{'=' * 60}{Style.RESET_ALL}")
    print(f"{Fore.GREEN}[+] Successful: {success_count}")
    print(f"{Fore.RED}[-] Failed: {fail_count}")
    print(f"{Fore.CYAN}Total Accounts: {len(accounts)}{Style.RESET_ALL}\n")

if __name__ == "__main__":
    main()

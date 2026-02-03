# XAGE Auto Register & Login Bot

Automated bot for registering and logging into the XAGE platform using Twitter authentication. Supports batch account processing with auto-complete tasks and anti-detection fingerprinting.

## 📋 Key Features

- ✅ **Automatic Twitter Authentication** - Login using Twitter OAuth
- 🔄 **Multi-Account Support** - Process multiple accounts simultaneously from file
- 🎯 **Auto Task Completion** - Automatically completes all available tasks
- 🛡️ **Browser Fingerprinting** - Unique fingerprint for each account (anti-detection)
- 🔁 **Retry Logic** - Automatic retry with exponential backoff for rate limiting
- 🎲 **Random Delays** - Random delays between tasks to avoid detection
- 📊 **Detailed Logging** - Colored and informative output
- 💎 **Referral Code Support** - Support for referral codes to earn bonus points

## 📦 Requirements

```bash
pip install requests colorama
```

### Dependencies:
- `requests` - For HTTP requests
- `colorama` - For colored terminal output

## 📁 File Structure

```
XAGE/
├── main.py          # Main script
├── auth.txt         # File containing Twitter auth tokens
└── README.md        # This documentation
```

## 🔧 Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install requests colorama
```

### 2. Prepare `auth.txt` File

Create an `auth.txt` file with the following format (one account per line):

#### Format 1 (with pipe):
```
auth_token_1|ct0_token_1
auth_token_2|ct0_token_2
auth_token_3|ct0_token_3
```

#### Format 2 (with colon):
```
auth_token_1:ct0_token_1
auth_token_2:ct0_token_2
auth_token_3:ct0_token_3
```

> **Note:** The bot automatically supports both formats

### 3. How to Get Twitter Tokens

1. Login to your Twitter/X account in browser
2. Open Developer Tools (F12)
3. Go to **Application** tab → **Cookies** → `https://x.com`
4. Find and copy the values of:
   - `auth_token`
   - `ct0`
5. Format: `auth_token|ct0` or `auth_token:ct0`

## 🚀 Usage

### Running the Bot

```bash
python main.py
```

### Execution Process

1. The bot will ask for a referral code (optional):
   ```
   Masukkan referral code: YOUR_REF_CODE
   ```
   > Press Enter to skip if you don't have a referral code

2. The bot will read all accounts from `auth.txt`
3. For each account, the bot will:
   - ✓ Generate unique fingerprint
   - ✓ Login using Twitter OAuth
   - ✓ Apply referral code (if provided)
   - ✓ Display account information
   - ✓ Auto-complete all available tasks
   - ✓ Display earned points

### Output Example

```
============================================================
          XAGE AUTO REGISTER & LOGIN BOT
============================================================

[INFO] Using referral code: ABC123
[INFO] Using auth file: auth.txt
[SUCCESS] Loaded 3 accounts from auth.txt

============================================================
Processing Account #1 (Line 1)
============================================================

├─ @username | Display Name
├─ Points: 1,250 | Ref: XYZ789 | Age: 45d
├─ Processing tasks...
├─ [1/5] Complete Daily Check-in
  └─ ✓ +100 pts → 1,350 total
├─ [2/5] Follow on Twitter
  └─ ✓ +50 pts → 1,400 total
...
└─ Completed 5/5 tasks ✓

┌─ Final Status:
├─ @username | Display Name
├─ Points: 1,500 | Ref: XYZ789 | Age: 45d
[SUCCESS] Account #1 processed successfully!
```

## ⚙️ Configuration

### Rate Limiting & Delays

The bot has built-in mechanisms to avoid rate limiting:

- **Task Delay:** 20-25 seconds (random) between each task
- **Retry Attempts:** Maximum 3 retries per task
- **Retry Delay:** 5s → 10s → 20s (exponential backoff)
- **Account Delay:** 3 seconds between accounts

### Fingerprinting

The bot automatically generates unique fingerprints for each account with:

- Random Chrome version (120-130)
- Random Edge version (matching Chrome)
- Random WebKit version
- Random Windows version (10.0 or 11.0)
- Random screen resolution
- Random language preferences
- Unique User-Agent per account

## 🎯 Task Completion Features

The bot supports various types of tasks:

- ✅ Daily check-in
- ✅ Social media tasks (Twitter follow, like, retweet)
- ✅ Link click tasks
- ✅ Referral tasks
- ✅ And other tasks available on the platform

### Retry Logic

If a task fails, the bot will:

1. Retry up to 3 times
2. Use exponential backoff (5s, 10s, 20s)
3. Display clear retry status
4. Skip task if all retries fail

## 📊 Output Colors

The bot uses color-coding for easy reading:

- 🔵 **CYAN** - General information
- 🟢 **GREEN** - Success
- 🔴 **RED** - Error
- 🟡 **YELLOW** - Warning
- 🟣 **MAGENTA** - Account header

## 🛡️ Anti-Detection Features

1. **Unique Fingerprints** - Each account gets a different fingerprint
2. **Random Delays** - Random delays to simulate human behavior
3. **Proper Headers** - Headers that match real browsers
4. **Cookie Management** - Proper cookie handling for Twitter OAuth

## ⚠️ Troubleshooting

### Auth Token Error

```
[ERROR] Failed to get OAuth token
```

**Solution:**
- Ensure `auth_token` and `ct0` are still valid
- Re-login to Twitter and get new tokens
- Ensure token format is correct (no extra spaces)

### Rate Limiting

```
[ERROR] Failed to complete task: 429
```

**Solution:**
- Bot will automatically retry with delay
- If still failing, wait a few minutes
- Reduce the number of accounts processed simultaneously

### No Tasks Found

```
[WARNING] No tasks found or already completed all tasks
```

**Solution:**
- All tasks might already be completed
- Check the XAGE dashboard manually
- Wait for new tasks to be available (usually daily reset)

## 📝 Tips & Best Practices

1. **Use Fresh Tokens** - Twitter tokens can expire, update regularly
2. **Don't Spam** - Give adequate delays between batch processes
3. **Monitor Output** - Pay attention to logs to detect issues
4. **Backup Data** - Keep a copy of `auth.txt` in a safe place
5. **Referral Code** - Use referral codes for extra bonus points

## 🔄 Update Log

### Version 1.0
- ✅ Initial release
- ✅ Multi-account support
- ✅ Auto task completion
- ✅ Browser fingerprinting
- ✅ Retry logic with exponential backoff
- ✅ Support multiple token formats
- ✅ Referral code integration

## 📞 Support

If you have questions or issues:

1. Check the **Troubleshooting** section above
2. Ensure all dependencies are installed
3. Verify `auth.txt` format is correct
4. Verify Twitter tokens are still valid

## ⚖️ Disclaimer

> **IMPORTANT:** This bot is created for educational purposes and personal automation. Users are fully responsible for the use of this bot. Ensure usage complies with XAGE and Twitter Terms of Service.

---

**Made with ❤️ for XAGE Community**

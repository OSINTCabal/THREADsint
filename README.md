# THREADsint

```
                =@@@@@@@@@@                
            @@@@@@@@@@@@@@@@@@@.           
          @@@@@@           *@@@@@@         
        @@@@@                 .@@@@        
       @@@@                     =@@@*      
      @@@@       .@@@@@@@@        @@@.     
      @@@      @@@@@@@@@@@@@      #@@@     
     @@@@       @@       %@@@              
     @@@                  +@@@             
     @@@          @@@@@@@@@@@@             
     @@@       :@@@@@@@@@@@@@@@@@          
     @@@      .@@@:        @@@@@@@@        
     @@@      @@@@        @@@@  @@@@       
     @@@@     .@@@.      @@@@    @@@       
      @@@      -@@@@@@@@@@@@     @@@+      
      @@@@        @@@@@@@%       @@@       
       @@@@                     @@@@       
        @@@@@                 %@@@@        
          @@@@@@           +@@@@@.         
            @@@@@@@@@@@@@@@@@@@            
                +@@@@@@@@@@                

 _____ _   _ ____  _____    _    ____  ____  _       _   
|_   _| | | |  _ \| ____|  / \  |  _ \/ ___|(_)_ __ | |_ 
  | | | |_| | |_) |  _|   / _ \ | | | \___ \| | '_ \| __|
  | | |  _  |  _ <| |___ / ___ \| |_| |___) | | | | | |_ 
  |_| |_| |_|_| \_\_____/_/   \_\____/|____/|_|_| |_|\__|
```

**Professional Threads Intelligence Gathering Tool for OSINT Investigations**

THREADsint is a terminal-based reconnaissance tool designed for licensed private investigators conducting social media intelligence operations on Meta's Threads platform. It provides comprehensive capabilities for user profiling, content analysis, and network mapping through the Threads API.

[![Python](https://img.shields.io/badge/Python-3.6+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![RapidAPI](https://img.shields.io/badge/API-RapidAPI-orange.svg)](https://rapidapi.com/maher.alkendi/api/threads-api4)

---

## ⚠️ Legal Notice

This tool is designed for **licensed private investigators** and security professionals conducting lawful investigations. Users are responsible for:
- Complying with all applicable federal, state, and local laws
- Adhering to their professional licensing requirements
- Respecting privacy rights and platform Terms of Service
- Using collected intelligence only for lawful investigative purposes

**Unauthorized surveillance or data collection may be illegal in your jurisdiction.**

---

## 🎯 Features

### 👤 User Intelligence
- **User Profile Analysis**: Retrieve comprehensive user information by username or ID
- **Content Timeline**: Extract all posts, reposts, and replies from target accounts
- **Activity Monitoring**: Track user engagement patterns and posting behavior
- **Follower Metrics**: Analyze account reach and influence

### 📝 Post Intelligence
- **URL to ID Conversion**: Extract post IDs from Threads URLs for further analysis
- **Post Deep-Dive**: Retrieve detailed metadata including engagement metrics
- **Related Content**: Discover connected threads and conversations
- **Comment Analysis**: Extract and analyze post comments and discussions

### 🔍 Search & Discovery
- **Top Results Search**: Find most relevant content for keywords
- **Recent Activity Search**: Monitor real-time discussions and trending topics
- **Profile Search**: Locate users and accounts of interest
- **Advanced Filtering**: Target specific timeframes and content types

### 🛡️ Professional Features
- **Request Tracking**: Automatic monthly usage tracking (50 requests/month on free tier)
- **Automatic Reset**: Usage counter automatically resets on the 1st of each month
- **Evidence Preservation**: JSON export of all findings with timestamps
- **Interactive CLI**: Professional terminal interface with colored output
- **OPSEC-Friendly**: Terminal-based operation for improved operational security
- **Secure Configuration**: API keys stored locally, never in version control

---

## 📋 Prerequisites

- **Python 3.6 or higher**
- **RapidAPI account** (free tier available)
- **Active internet connection**
- Compatible with Linux, macOS, and Windows

---

## 🚀 Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/THREADsint.git
cd THREADsint
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Get Your RapidAPI Key

1. **Sign up for RapidAPI** (if you don't have an account)
   - Visit: [https://rapidapi.com/](https://rapidapi.com/)
   - Create a free account

2. **Subscribe to Threads API**
   - Go to: [https://rapidapi.com/maher.alkendi/api/threads-api4](https://rapidapi.com/Lundehund/api/threads-api4)
   - Click **"Subscribe to Test"**
   - Select the **FREE plan** (50 requests/month)
   - Complete the subscription

3. **Copy Your API Key**
   - On the API page, go to the **"Code Snippets"** section
   - Look for `x-rapidapi-key` in the headers
   - Copy the entire key (looks like: `abc123def456...`)

### Step 4: Run THREADsint

```bash
python3 THREADsint.py
```

### Step 5: Configure Your API Key (First Run)

1. When the menu appears, select **Option 1: Set RapidAPI Key**
2. Paste your API key when prompted
3. The key will be saved securely to `threadsint_config.json`
4. You're ready to start investigating!

---

## 💡 Usage

### Quick Start Guide

```bash
# Launch the tool
python3 THREADsint.py

# First time setup
1. Select option 1 to configure API key
2. Paste your RapidAPI key
3. Start investigating!
```

### Basic Investigation Workflow

#### 1️⃣ **Profile Investigation**

```
Select option 3: "Get User Info (by Username)"
Enter target username (e.g., "reuters")
Review profile information
Export to JSON for documentation (if needed)
```

#### 2️⃣ **Content Timeline Analysis**

```
Note the User ID from profile lookup
Select option 5: "Get User Posts"
Enter the User ID
Analyze posting patterns and engagement
Export timeline for case file
```

#### 3️⃣ **Search Operations**

```
Select option 12: "Search Top Results"
Enter investigation keywords
Review matching content
Follow leads to specific users
```

---

## 📊 API Usage Tracking

THREADsint automatically tracks your API usage to prevent exceeding plan limits:

| Feature | Details |
|---------|---------|
| **Free Tier Limit** | 50 requests per month |
| **Tracking** | Each API call is automatically logged |
| **Monthly Reset** | Counter automatically resets on the 1st of each month |
| **Display** | Remaining requests shown on main menu |
| **Protection** | Tool blocks requests if limit reached |

Usage data is stored in `threadsint_usage.json` and persists between sessions.

### Example Usage Display:
```
API Requests: 42/50 remaining this month (2025-01)
```

---

## 📁 File Structure

```
THREADsint/
├── THREADsint.py              # Main tool
├── README.md                  # This file
├── requirements.txt           # Python dependencies
├── LICENSE                    # MIT License
├── .gitignore                # Ignored files
├── threadsint_config.json    # API key (auto-generated, DO NOT COMMIT)
└── threadsint_usage.json     # Usage tracking (auto-generated)
```

### Exported Investigation Data

All exported data is saved in timestamped JSON files:

- `threads_user_[username]_YYYYMMDD_HHMMSS.json` - User profiles
- `threads_posts_[userid]_YYYYMMDD_HHMMSS.json` - Post timelines
- `threads_reposts_[userid]_YYYYMMDD_HHMMSS.json` - Reposted content
- `threads_replies_[userid]_YYYYMMDD_HHMMSS.json` - User replies
- `threads_search_top_[query]_YYYYMMDD_HHMMSS.json` - Top search results
- `threads_search_recent_[query]_YYYYMMDD_HHMMSS.json` - Recent search results
- `threads_search_profiles_[query]_YYYYMMDD_HHMMSS.json` - Profile search results

---

## 🔒 Security & Privacy

### Configuration Files

- **`threadsint_config.json`** - Contains your API key (**DO NOT COMMIT TO GIT**)
- **`threadsint_usage.json`** - Usage tracking data (safe to commit)
- Both files are automatically excluded via `.gitignore`

### Best Practices

1. **Never commit API keys** to version control
2. Use ProxyChains for enhanced anonymity (if required)
3. Store exported evidence on encrypted drives
4. Follow proper chain of custody procedures
5. Document all intelligence gathering activities
6. Use dedicated investigation workstations
7. Regularly rotate API keys for security

### ProxyChains Configuration (Optional)

For enhanced operational security:

```bash
proxychains4 python3 THREADsint.py
```

---

## 🛠️ Troubleshooting

### Problem: "API key not configured!"

**Solution:**
```
1. Run the tool: python3 THREADsint.py
2. Select option 1: "Set RapidAPI Key"
3. Paste your key from RapidAPI dashboard
4. Try your search again
```

### Problem: "No API requests remaining!"

**Solution:**
```
- Wait until the 1st of next month for automatic reset
- OR upgrade to a paid plan on RapidAPI
- OR create a new RapidAPI account (not recommended)
```

### Problem: "Request timed out"

**Solution:**
```
- Check your internet connection
- Try the request again
- Verify RapidAPI service status
- Check if you're behind a restrictive firewall
```

### Problem: "HTTP 404 - User not found"

**Solution:**
```
- Verify the username/ID is correct
- Check if the account still exists
- Ensure there are no typos in the input
```

### Problem: Import errors on installation

**Solution:**
```bash
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

---

## 📖 Investigation Examples

### Example 1: Subject Profile Development

**Objective**: Profile target user "exampleuser"

```
1. Get User Info by Username → "exampleuser"
   - Record User ID, follower count, bio
   - Note verification status
   
2. Get User Posts → [User ID]
   - Analyze posting patterns and topics
   - Identify time zones and activity hours
   
3. Get User Replies → [User ID]
   - Identify associates and contacts
   - Map social connections
   
4. Export all results for case file
```

### Example 2: Content Monitoring

**Objective**: Monitor discussions about "company_name"

```
1. Search Top Results → "company_name"
   - Identify key posters
   - Note sentiment and themes
   
2. Get User Info for each poster
   - Build network map
   - Identify influencers
   
3. Get Post Comments on key threads
   - Extract participant data
   - Analyze engagement patterns
   
4. Set up periodic re-checks
```

### Example 3: Timeline Reconstruction

**Objective**: Document subject's activity on specific date

```
1. Get User Posts → [User ID]
   - Filter by timestamp
   - Document all activity
   
2. Get Related Posts for each
   - Establish context
   - Identify related accounts
   
3. Get Post Comments
   - Document interactions
   - Identify associates
   
4. Export chronological timeline
   - Preserve evidence
   - Prepare case documentation
```

---

## 📈 API Endpoints Reference

| Category | Endpoint | Function |
|----------|----------|----------|
| **User** | `/api/user/info` | Retrieve user profile by username or ID |
| **User** | `/api/user/posts` | Get user's post timeline |
| **User** | `/api/user/reposts` | Get user's reposted content |
| **User** | `/api/user/replies` | Get user's reply history |
| **Post** | `/api/post/get-id` | Extract post ID from URL |
| **Post** | `/api/post/detail` | Get detailed post information |
| **Post** | `/api/post/related` | Find related posts/threads |
| **Post** | `/api/post/comments` | Extract post comments |
| **Search** | `/api/search/top` | Search top results |
| **Search** | `/api/search/recent` | Search recent activity |
| **Search** | `/api/search/profiles` | Search user profiles |

Full API documentation: [https://rapidapi.com/Lundehund/api/threads-api4](https://rapidapi.com/Lundehund/api/threads-api4)

---

## 🔄 Updates & Maintenance

### Check for Updates

```bash
cd THREADsint
git pull origin main
pip install -r requirements.txt --upgrade
```

### Version Information

Check the tool version and configuration:
```
Run THREADsint.py
Select option 2: "View Current Configuration"
```

---

## 🤝 Contributing

Contributions from licensed investigators and security professionals are welcome!

### How to Contribute

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/NewFeature
   ```
3. **Commit your changes**
   ```bash
   git commit -m 'Add NewFeature'
   ```
4. **Push to branch**
   ```bash
   git push origin feature/NewFeature
   ```
5. **Open a Pull Request**

### Contribution Guidelines

- Maintain professional code quality
- Add documentation for new features
- Test thoroughly before submitting
- Follow existing code style
- Update README with new features

---

## 📝 Changelog

### Version 1.0.0 (2025-01-15)

- ✅ Initial release
- ✅ User intelligence gathering (username & ID lookup)
- ✅ Post analysis capabilities (posts, reposts, replies)
- ✅ Search and discovery features (top, recent, profiles)
- ✅ Automatic usage tracking with monthly reset
- ✅ JSON export functionality
- ✅ Interactive CLI menu system
- ✅ Secure API key configuration

---

## 📄 License

MIT License - See [LICENSE](LICENSE) file for full details.

---

## 👤 Author

Developed by a licensed private investigator for the OSINT community.

For questions, issues, or feature requests, please open an issue on GitHub.

---

## 🔗 Resources

### API & Documentation
- **Threads API on RapidAPI**: [https://rapidapi.com/Lundehund/api/threads-api4](https://rapidapi.com/Lundehund/api/threads-api4)
- **RapidAPI Hub**: [https://rapidapi.com/](https://rapidapi.com/)
- **Threads Platform**: [https://www.threads.net/](https://www.threads.net/)

### OSINT Resources
- **OSINT Framework**: [https://osintframework.com/](https://osintframework.com/)
- **IntelTechniques**: [https://inteltechniques.com/](https://inteltechniques.com/)
- **Bellingcat**: [https://www.bellingcat.com/](https://www.bellingcat.com/)

### Related Tools
- Check out the author's other OSINT tools for comprehensive investigations

---

## ⚖️ Disclaimer

This tool is provided for lawful investigative purposes only. The author assumes no liability for misuse or any damages resulting from the use of this software. Users are solely responsible for ensuring their use complies with all applicable laws and regulations.

**The tool does not:**
- Bypass any platform security measures
- Access non-public information
- Violate Threads Terms of Service
- Enable unauthorized access to accounts

**This tool only accesses publicly available information through the official Threads API.**

---

## 🌟 Support the Project

If you find THREADsint useful for your investigations:

- ⭐ Star this repository
- 🐛 Report bugs and issues
- 💡 Suggest new features
- 📖 Improve documentation
- 🤝 Contribute code

---

## 📧 Contact

For professional inquiries or collaboration opportunities, please open an issue on GitHub.

---

**Stay Legal. Stay Ethical. Stay Professional.**

*THREADsint - Professional Threads Intelligence for Professional Investigators*

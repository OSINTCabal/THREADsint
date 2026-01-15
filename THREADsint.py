#!/usr/bin/env python3
"""
THREADsint - Threads Intelligence Gathering Tool
Developed for OSINT investigations of Threads profiles and content

GitHub: https://github.com/yourusername/THREADsint
RapidAPI: https://rapidapi.com/maher.alkendi/api/threads-api4
"""

import requests
import json
import sys
import os
from datetime import datetime
from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

# Configuration
CONFIG_FILE = 'threadsint_config.json'
USAGE_FILE = 'threadsint_usage.json'

# ASCII Art
BANNER = f"""{Fore.CYAN}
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
{Style.RESET_ALL}"""

TITLE = f"""{Fore.YELLOW}
 _____ _   _ ____  _____    _    ____  ____  _       _   
|_   _| | | |  _ \| ____|  / \  |  _ \/ ___|(_)_ __ | |_ 
  | | | |_| | |_) |  _|   / _ \ | | | \___ \| | '_ \| __|
  | | |  _  |  _ <| |___ / ___ \| |_| |___) | | | | | |_ 
  |_| |_| |_|_| \_\_____/_/   \_\____/|____/|_|_| |_|\__|
{Style.RESET_ALL}"""

class THREADsint:
    def __init__(self):
        self.api_key = None
        self.base_url = "https://threads-api4.p.rapidapi.com/api"
        self.headers = {
            'x-rapidapi-host': 'threads-api4.p.rapidapi.com'
        }
        self.load_config()
        self.load_usage()
        
    def load_config(self):
        """Load API configuration from file"""
        if os.path.exists(CONFIG_FILE):
            try:
                with open(CONFIG_FILE, 'r') as f:
                    config = json.load(f)
                    self.api_key = config.get('api_key')
                    if self.api_key:
                        self.headers['x-rapidapi-key'] = self.api_key
            except Exception as e:
                print(f"{Fore.RED}Error loading config: {str(e)}{Style.RESET_ALL}")
        
    def save_config(self):
        """Save API configuration to file"""
        try:
            config = {'api_key': self.api_key}
            with open(CONFIG_FILE, 'w') as f:
                json.dump(config, f, indent=4)
            print(f"{Fore.GREEN}Configuration saved!{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}Error saving config: {str(e)}{Style.RESET_ALL}")
    
    def load_usage(self):
        """Load usage tracking from file"""
        current_month = datetime.now().strftime('%Y-%m')
        
        if os.path.exists(USAGE_FILE):
            try:
                with open(USAGE_FILE, 'r') as f:
                    usage = json.load(f)
                    stored_month = usage.get('month')
                    
                    # Check if it's a new month - reset credits
                    if stored_month != current_month:
                        self.requests_remaining = 50
                        self.requests_used = 0
                        self.current_month = current_month
                        print(f"{Fore.GREEN}New month detected! Credits reset to 50.{Style.RESET_ALL}")
                        self.save_usage()
                    else:
                        self.requests_remaining = usage.get('requests_remaining', 50)
                        self.requests_used = usage.get('requests_used', 0)
                        self.current_month = stored_month
            except Exception as e:
                print(f"{Fore.RED}Error loading usage data: {str(e)}{Style.RESET_ALL}")
                self.initialize_usage()
        else:
            self.initialize_usage()
    
    def initialize_usage(self):
        """Initialize usage tracking"""
        self.requests_remaining = 50
        self.requests_used = 0
        self.current_month = datetime.now().strftime('%Y-%m')
        self.save_usage()
    
    def save_usage(self):
        """Save usage tracking to file"""
        try:
            usage = {
                'month': self.current_month,
                'requests_remaining': self.requests_remaining,
                'requests_used': self.requests_used,
                'last_updated': datetime.now().isoformat()
            }
            with open(USAGE_FILE, 'w') as f:
                json.dump(usage, f, indent=4)
        except Exception as e:
            print(f"{Fore.RED}Error saving usage data: {str(e)}{Style.RESET_ALL}")
    
    def decrement_usage(self):
        """Decrement the request counter"""
        if self.requests_remaining > 0:
            self.requests_remaining -= 1
            self.requests_used += 1
            self.save_usage()
            print(f"{Fore.YELLOW}Requests remaining this month: {self.requests_remaining}/50{Style.RESET_ALL}")
        else:
            print(f"{Fore.RED}No requests remaining this month! Limit will reset on the 1st.{Style.RESET_ALL}")
            return False
        return True
    
    def check_api_key(self):
        """Check if API key is configured"""
        if not self.api_key:
            print(f"{Fore.RED}API key not configured!{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}Please set your RapidAPI key using option 1 in the menu.{Style.RESET_ALL}")
            print(f"{Fore.CYAN}Get your API key at: https://rapidapi.com/maher.alkendi/api/threads-api4{Style.RESET_ALL}")
            return False
        return True
    
    def make_request(self, endpoint, params=None):
        """Make API request with error handling"""
        if not self.check_api_key():
            return None
        
        if self.requests_remaining <= 0:
            print(f"{Fore.RED}No API requests remaining! Limit resets at the start of next month.{Style.RESET_ALL}")
            return None
        
        try:
            url = f"{self.base_url}/{endpoint}"
            print(f"{Fore.CYAN}Making request to: {endpoint}{Style.RESET_ALL}")
            
            response = requests.get(url, headers=self.headers, params=params, timeout=30)
            
            # Decrement counter after successful request
            self.decrement_usage()
            
            if response.status_code == 200:
                return response.json()
            else:
                print(f"{Fore.RED}Error: HTTP {response.status_code}{Style.RESET_ALL}")
                print(f"{Fore.RED}Response: {response.text}{Style.RESET_ALL}")
                return None
                
        except requests.exceptions.Timeout:
            print(f"{Fore.RED}Request timed out{Style.RESET_ALL}")
            return None
        except requests.exceptions.RequestException as e:
            print(f"{Fore.RED}Request error: {str(e)}{Style.RESET_ALL}")
            return None
    
    def export_results(self, data, filename):
        """Export results to JSON file"""
        try:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            export_file = f"{filename}_{timestamp}.json"
            
            with open(export_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
            
            print(f"{Fore.GREEN}Results exported to: {export_file}{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}Error exporting results: {str(e)}{Style.RESET_ALL}")
    
    def display_user_info(self, data):
        """Display user information"""
        if not data:
            return
        
        print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        print(f"{Fore.GREEN}USER INFORMATION{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        
        # Navigate the data structure
        if 'data' in data:
            user_data = data['data']
            
            if 'user' in user_data:
                user = user_data['user']
                print(f"{Fore.YELLOW}Username:{Style.RESET_ALL} {user.get('username', 'N/A')}")
                print(f"{Fore.YELLOW}User ID:{Style.RESET_ALL} {user.get('pk', 'N/A')}")
                print(f"{Fore.YELLOW}Full Name:{Style.RESET_ALL} {user.get('full_name', 'N/A')}")
                print(f"{Fore.YELLOW}Bio:{Style.RESET_ALL} {user.get('biography', 'N/A')}")
                print(f"{Fore.YELLOW}Verified:{Style.RESET_ALL} {user.get('is_verified', False)}")
                print(f"{Fore.YELLOW}Followers:{Style.RESET_ALL} {user.get('follower_count', 'N/A')}")
                print(f"{Fore.YELLOW}Profile URL:{Style.RESET_ALL} https://www.threads.net/@{user.get('username', '')}")
            
            if 'reply_threads' in user_data:
                print(f"{Fore.YELLOW}Total Threads:{Style.RESET_ALL} {len(user_data.get('reply_threads', []))}")
        
        print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")
    
    def display_posts(self, data, title="POSTS"):
        """Display posts/threads"""
        if not data:
            return
        
        print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        print(f"{Fore.GREEN}{title}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        
        posts = []
        
        # Extract posts from various data structures
        if 'data' in data:
            if 'reply_threads' in data['data']:
                posts = data['data']['reply_threads']
            elif 'threads' in data['data']:
                posts = data['data']['threads']
        
        if not posts:
            print(f"{Fore.YELLOW}No posts found{Style.RESET_ALL}")
            return
        
        for idx, post in enumerate(posts, 1):
            thread_item = post.get('thread_items', [{}])[0]
            thread_post = thread_item.get('post', {})
            
            print(f"\n{Fore.YELLOW}[{idx}] Post ID:{Style.RESET_ALL} {thread_post.get('pk', 'N/A')}")
            
            caption = thread_post.get('caption', {})
            if caption:
                text = caption.get('text', 'No text')
                print(f"{Fore.WHITE}{text[:200]}...{Style.RESET_ALL}" if len(text) > 200 else f"{Fore.WHITE}{text}{Style.RESET_ALL}")
            
            print(f"{Fore.CYAN}Likes:{Style.RESET_ALL} {thread_post.get('like_count', 0)}")
            print(f"{Fore.CYAN}Timestamp:{Style.RESET_ALL} {datetime.fromtimestamp(thread_post.get('taken_at', 0)).strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"{Fore.CYAN}{'-'*60}{Style.RESET_ALL}")
        
        print(f"\n{Fore.GREEN}Total posts displayed: {len(posts)}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")
    
    def display_search_results(self, data, search_type="SEARCH"):
        """Display search results"""
        if not data:
            return
        
        print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        print(f"{Fore.GREEN}{search_type} RESULTS{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        
        results = []
        
        if 'data' in data:
            results = data['data'].get('users', []) if 'users' in data['data'] else data['data'].get('threads', [])
        
        if not results:
            print(f"{Fore.YELLOW}No results found{Style.RESET_ALL}")
            return
        
        for idx, item in enumerate(results, 1):
            print(f"\n{Fore.YELLOW}[{idx}]{Style.RESET_ALL}")
            
            # Handle user results
            if 'user' in item:
                user = item['user']
                print(f"{Fore.WHITE}Username:{Style.RESET_ALL} @{user.get('username', 'N/A')}")
                print(f"{Fore.WHITE}Name:{Style.RESET_ALL} {user.get('full_name', 'N/A')}")
                print(f"{Fore.WHITE}Followers:{Style.RESET_ALL} {user.get('follower_count', 'N/A')}")
                print(f"{Fore.WHITE}Verified:{Style.RESET_ALL} {user.get('is_verified', False)}")
            
            # Handle thread results
            if 'thread_items' in item:
                thread_item = item['thread_items'][0]
                post = thread_item.get('post', {})
                caption = post.get('caption', {})
                
                if caption:
                    text = caption.get('text', 'No text')
                    print(f"{Fore.WHITE}{text[:200]}...{Style.RESET_ALL}" if len(text) > 200 else f"{Fore.WHITE}{text}{Style.RESET_ALL}")
                
                print(f"{Fore.CYAN}Likes:{Style.RESET_ALL} {post.get('like_count', 0)}")
            
            print(f"{Fore.CYAN}{'-'*60}{Style.RESET_ALL}")
        
        print(f"\n{Fore.GREEN}Total results: {len(results)}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")
    
    # API Methods
    def get_user_info_by_username(self, username):
        """Get user info by username"""
        data = self.make_request('user/info', {'username': username})
        if data:
            self.display_user_info(data)
            
            export = input(f"\n{Fore.CYAN}Export results? (y/n): {Style.RESET_ALL}").lower()
            if export == 'y':
                self.export_results(data, f'threads_user_{username}')
        return data
    
    def get_user_info_by_id(self, user_id):
        """Get user info by ID"""
        data = self.make_request('user/info', {'id': user_id})
        if data:
            self.display_user_info(data)
            
            export = input(f"\n{Fore.CYAN}Export results? (y/n): {Style.RESET_ALL}").lower()
            if export == 'y':
                self.export_results(data, f'threads_user_{user_id}')
        return data
    
    def get_user_posts(self, user_id):
        """Get user posts"""
        data = self.make_request('user/posts', {'user_id': user_id})
        if data:
            self.display_posts(data, "USER POSTS")
            
            export = input(f"\n{Fore.CYAN}Export results? (y/n): {Style.RESET_ALL}").lower()
            if export == 'y':
                self.export_results(data, f'threads_posts_{user_id}')
        return data
    
    def get_user_reposts(self, user_id):
        """Get user reposts"""
        data = self.make_request('user/reposts', {'user_id': user_id})
        if data:
            self.display_posts(data, "USER REPOSTS")
            
            export = input(f"\n{Fore.CYAN}Export results? (y/n): {Style.RESET_ALL}").lower()
            if export == 'y':
                self.export_results(data, f'threads_reposts_{user_id}')
        return data
    
    def get_user_replies(self, user_id):
        """Get user replies"""
        data = self.make_request('user/replies', {'user_id': user_id})
        if data:
            self.display_posts(data, "USER REPLIES")
            
            export = input(f"\n{Fore.CYAN}Export results? (y/n): {Style.RESET_ALL}").lower()
            if export == 'y':
                self.export_results(data, f'threads_replies_{user_id}')
        return data
    
    def get_post_id_by_url(self, url):
        """Get post ID by URL"""
        data = self.make_request('post/get-id', {'url': url})
        if data:
            print(f"\n{Fore.GREEN}Post ID extracted:{Style.RESET_ALL}")
            print(json.dumps(data, indent=4))
        return data
    
    def get_post_detail(self, post_id):
        """Get post details"""
        data = self.make_request('post/detail', {'post_id': post_id})
        if data:
            self.display_posts(data, "POST DETAILS")
            
            export = input(f"\n{Fore.CYAN}Export results? (y/n): {Style.RESET_ALL}").lower()
            if export == 'y':
                self.export_results(data, f'threads_post_{post_id}')
        return data
    
    def get_related_posts(self, post_id):
        """Get related posts"""
        data = self.make_request('post/related', {'post_id': post_id})
        if data:
            self.display_posts(data, "RELATED POSTS")
            
            export = input(f"\n{Fore.CYAN}Export results? (y/n): {Style.RESET_ALL}").lower()
            if export == 'y':
                self.export_results(data, f'threads_related_{post_id}')
        return data
    
    def get_post_comments(self, post_id):
        """Get post comments"""
        data = self.make_request('post/comments', {'post_id': post_id})
        if data:
            self.display_posts(data, "POST COMMENTS")
            
            export = input(f"\n{Fore.CYAN}Export results? (y/n): {Style.RESET_ALL}").lower()
            if export == 'y':
                self.export_results(data, f'threads_comments_{post_id}')
        return data
    
    def search_top(self, query):
        """Search top results"""
        data = self.make_request('search/top', {'query': query})
        if data:
            self.display_search_results(data, "TOP SEARCH")
            
            export = input(f"\n{Fore.CYAN}Export results? (y/n): {Style.RESET_ALL}").lower()
            if export == 'y':
                self.export_results(data, f'threads_search_top_{query}')
        return data
    
    def search_recent(self, query):
        """Search recent results"""
        data = self.make_request('search/recent', {'query': query})
        if data:
            self.display_search_results(data, "RECENT SEARCH")
            
            export = input(f"\n{Fore.CYAN}Export results? (y/n): {Style.RESET_ALL}").lower()
            if export == 'y':
                self.export_results(data, f'threads_search_recent_{query}')
        return data
    
    def search_profiles(self, query):
        """Search profiles"""
        data = self.make_request('search/profiles', {'query': query})
        if data:
            self.display_search_results(data, "PROFILE SEARCH")
            
            export = input(f"\n{Fore.CYAN}Export results? (y/n): {Style.RESET_ALL}").lower()
            if export == 'y':
                self.export_results(data, f'threads_search_profiles_{query}')
        return data

def print_banner():
    """Print banner"""
    os.system('clear' if os.name != 'nt' else 'cls')
    print(BANNER)
    print(TITLE)
    print(f"{Fore.WHITE}Threads Intelligence Gathering Tool for OSINT Investigations{Style.RESET_ALL}")
    print(f"{Fore.WHITE}Developed for Licensed Private Investigators{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")

def main_menu():
    """Display main menu"""
    tool = THREADsint()
    
    while True:
        print_banner()
        print(f"{Fore.YELLOW}API Requests: {tool.requests_remaining}/50 remaining this month ({tool.current_month}){Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        
        print(f"\n{Fore.GREEN}CONFIGURATION{Style.RESET_ALL}")
        print(f"{Fore.WHITE}1.{Style.RESET_ALL} Set RapidAPI Key")
        print(f"{Fore.WHITE}2.{Style.RESET_ALL} View Current Configuration")
        
        print(f"\n{Fore.GREEN}USER INTELLIGENCE{Style.RESET_ALL}")
        print(f"{Fore.WHITE}3.{Style.RESET_ALL} Get User Info (by Username)")
        print(f"{Fore.WHITE}4.{Style.RESET_ALL} Get User Info (by ID)")
        print(f"{Fore.WHITE}5.{Style.RESET_ALL} Get User Posts")
        print(f"{Fore.WHITE}6.{Style.RESET_ALL} Get User Reposts")
        print(f"{Fore.WHITE}7.{Style.RESET_ALL} Get User Replies")
        
        print(f"\n{Fore.GREEN}POST INTELLIGENCE{Style.RESET_ALL}")
        print(f"{Fore.WHITE}8.{Style.RESET_ALL} Get Post ID from URL")
        print(f"{Fore.WHITE}9.{Style.RESET_ALL} Get Post Details")
        print(f"{Fore.WHITE}10.{Style.RESET_ALL} Get Related Posts")
        print(f"{Fore.WHITE}11.{Style.RESET_ALL} Get Post Comments")
        
        print(f"\n{Fore.GREEN}SEARCH & DISCOVERY{Style.RESET_ALL}")
        print(f"{Fore.WHITE}12.{Style.RESET_ALL} Search Top Results")
        print(f"{Fore.WHITE}13.{Style.RESET_ALL} Search Recent Results")
        print(f"{Fore.WHITE}14.{Style.RESET_ALL} Search Profiles")
        
        print(f"\n{Fore.WHITE}0.{Style.RESET_ALL} Exit")
        
        print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        choice = input(f"{Fore.YELLOW}Select option: {Style.RESET_ALL}").strip()
        
        if choice == '0':
            print(f"\n{Fore.GREEN}Thank you for using THREADsint!{Style.RESET_ALL}")
            sys.exit(0)
        
        elif choice == '1':
            print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
            print(f"{Fore.GREEN}RapidAPI Key Configuration{Style.RESET_ALL}")
            print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
            print(f"\n{Fore.YELLOW}Get your API key at:{Style.RESET_ALL}")
            print(f"{Fore.WHITE}https://rapidapi.com/maher.alkendi/api/threads-api4{Style.RESET_ALL}\n")
            print(f"{Fore.YELLOW}Steps:{Style.RESET_ALL}")
            print(f"{Fore.WHITE}1. Sign up for RapidAPI (free account){Style.RESET_ALL}")
            print(f"{Fore.WHITE}2. Subscribe to Threads API (free tier available){Style.RESET_ALL}")
            print(f"{Fore.WHITE}3. Copy your API key from the dashboard{Style.RESET_ALL}")
            print(f"{Fore.WHITE}4. Paste it below{Style.RESET_ALL}\n")
            
            api_key = input(f"{Fore.CYAN}Enter your RapidAPI key: {Style.RESET_ALL}").strip()
            if api_key:
                tool.api_key = api_key
                tool.headers['x-rapidapi-key'] = api_key
                tool.save_config()
            else:
                print(f"{Fore.RED}No API key entered.{Style.RESET_ALL}")
            input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
        
        elif choice == '2':
            print(f"\n{Fore.GREEN}Current Configuration:{Style.RESET_ALL}")
            if tool.api_key:
                print(f"{Fore.YELLOW}API Key:{Style.RESET_ALL} {'*' * 10}{tool.api_key[-10:]}")
            else:
                print(f"{Fore.YELLOW}API Key:{Style.RESET_ALL} Not configured")
            print(f"{Fore.YELLOW}Requests Remaining:{Style.RESET_ALL} {tool.requests_remaining}/50")
            print(f"{Fore.YELLOW}Requests Used:{Style.RESET_ALL} {tool.requests_used}")
            print(f"{Fore.YELLOW}Current Month:{Style.RESET_ALL} {tool.current_month}")
            input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
        
        elif choice == '3':
            username = input(f"\n{Fore.CYAN}Enter username: {Style.RESET_ALL}").strip()
            if username:
                tool.get_user_info_by_username(username)
            input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
        
        elif choice == '4':
            user_id = input(f"\n{Fore.CYAN}Enter user ID: {Style.RESET_ALL}").strip()
            if user_id:
                tool.get_user_info_by_id(user_id)
            input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
        
        elif choice == '5':
            user_id = input(f"\n{Fore.CYAN}Enter user ID: {Style.RESET_ALL}").strip()
            if user_id:
                tool.get_user_posts(user_id)
            input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
        
        elif choice == '6':
            user_id = input(f"\n{Fore.CYAN}Enter user ID: {Style.RESET_ALL}").strip()
            if user_id:
                tool.get_user_reposts(user_id)
            input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
        
        elif choice == '7':
            user_id = input(f"\n{Fore.CYAN}Enter user ID: {Style.RESET_ALL}").strip()
            if user_id:
                tool.get_user_replies(user_id)
            input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
        
        elif choice == '8':
            url = input(f"\n{Fore.CYAN}Enter Threads post URL: {Style.RESET_ALL}").strip()
            if url:
                tool.get_post_id_by_url(url)
            input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
        
        elif choice == '9':
            post_id = input(f"\n{Fore.CYAN}Enter post ID: {Style.RESET_ALL}").strip()
            if post_id:
                tool.get_post_detail(post_id)
            input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
        
        elif choice == '10':
            post_id = input(f"\n{Fore.CYAN}Enter post ID: {Style.RESET_ALL}").strip()
            if post_id:
                tool.get_related_posts(post_id)
            input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
        
        elif choice == '11':
            post_id = input(f"\n{Fore.CYAN}Enter post ID: {Style.RESET_ALL}").strip()
            if post_id:
                tool.get_post_comments(post_id)
            input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
        
        elif choice == '12':
            query = input(f"\n{Fore.CYAN}Enter search query: {Style.RESET_ALL}").strip()
            if query:
                tool.search_top(query)
            input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
        
        elif choice == '13':
            query = input(f"\n{Fore.CYAN}Enter search query: {Style.RESET_ALL}").strip()
            if query:
                tool.search_recent(query)
            input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
        
        elif choice == '14':
            query = input(f"\n{Fore.CYAN}Enter search query: {Style.RESET_ALL}").strip()
            if query:
                tool.search_profiles(query)
            input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
        
        else:
            print(f"{Fore.RED}Invalid option!{Style.RESET_ALL}")
            input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")

if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}Interrupted by user{Style.RESET_ALL}")
        sys.exit(0)

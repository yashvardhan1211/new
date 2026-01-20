#!/usr/bin/env python3
"""
Time-based Spotify Gym Automation
Automatically starts gym playlist at 5 PM every day
"""

import asyncio
import schedule
import time
import subprocess
from datetime import datetime
from droidrun import AdbTools

GYM_PLAYLIST_ID = "5Dv1B0cvRY8O3pPaxRCEtz"
GYM_TIME = "17:00"  # 5 PM in 24-hour format

class GymScheduler:
    def __init__(self):
        self.tools = AdbTools()
        
    async def run_adb_command(self, command):
        """Run ADB command directly"""
        try:
            result = subprocess.run(['adb', 'shell'] + command.split(), 
                                  capture_output=True, text=True)
            return result.returncode == 0
        except Exception as e:
            print(f"ADB command failed: {e}")
            return False
    
    async def start_gym_playlist(self):
        """Start the gym playlist automation"""
        current_time = datetime.now().strftime("%H:%M")
        print(f"\n🕐 GYM TIME! ({current_time})")
        print("🚀 STARTING SPOTIFY GYM AUTOMATION")
        print("=" * 50)
        
        try:
            # Step 1: Open playlist via deep link
            print("🎵 Opening your gym playlist...")
            deep_link_cmd = f"am start -a android.intent.action.VIEW -d spotify:playlist:{GYM_PLAYLIST_ID}"
            
            if await self.run_adb_command(deep_link_cmd):
                print("✅ Gym playlist opened successfully")
            else:
                print("❌ Deep link failed, trying regular Spotify...")
                await self.tools.start_app("com.spotify.music")
            
            await asyncio.sleep(5)
            
            # Step 2: Start playback with multiple attempts
            print("▶️ Starting gym music...")
            await self.tools.press_key("KEYCODE_MEDIA_PLAY")
            await asyncio.sleep(2)
            
            # Second attempt
            await self.tools.press_key("KEYCODE_MEDIA_PLAY")
            await asyncio.sleep(1)
            
            # Try space key as backup
            await self.tools.press_key("KEYCODE_SPACE")
            
            print("\n✅ GYM AUTOMATION COMPLETED!")
            print("💪 Time to hit the gym! Music is playing!")
            print("🎵 Your workout playlist is ready!")
            
        except Exception as e:
            print(f"\n❌ Gym automation failed: {e}")
    
    def schedule_gym_time(self):
        """Schedule the gym automation for 5 PM daily"""
        print("⏰ SPOTIFY GYM SCHEDULER")
        print("=" * 40)
        print(f"🎯 Scheduled for: {GYM_TIME} (5 PM) daily")
        print("🎵 Playlist: Gym Workout")
        print("💪 Get ready for your daily workout!")
        print("=" * 40)
        
        # Schedule the automation
        schedule.every().day.at(GYM_TIME).do(self.run_scheduled_gym)
        
        print(f"\n✅ Gym automation scheduled for {GYM_TIME} every day")
        print("🔄 Scheduler is now running...")
        print("⏰ Current time:", datetime.now().strftime("%H:%M"))
        print("🛑 Press Ctrl+C to stop scheduler")
        
        # Run the scheduler loop
        try:
            while True:
                schedule.run_pending()
                time.sleep(60)  # Check every minute
        except KeyboardInterrupt:
            print("\n🛑 Gym scheduler stopped")
            print("👋 See you at the gym!")
    
    def run_scheduled_gym(self):
        """Run the gym automation when scheduled time arrives"""
        print(f"\n🔔 SCHEDULED GYM TIME ALERT!")
        print("🎵 Starting your workout playlist...")
        
        # Run the async automation
        asyncio.run(self.start_gym_playlist())

def main():
    """Main entry point"""
    print("🤖 SPOTIFY GYM SCHEDULER - 5 PM AUTOMATION")
    print("Automatically starts your gym playlist at 5 PM daily")
    print("=" * 60)
    
    scheduler = GymScheduler()
    
    print("\n🎯 OPTIONS:")
    print("1. ▶️  Test gym automation now")
    print("2. ⏰ Schedule for 5 PM daily")
    print("3. 🚪 Exit")
    
    while True:
        try:
            choice = input("\n🔢 Choose option (1-3): ").strip()
            
            if choice == "1":
                print("\n🧪 Testing gym automation now...")
                asyncio.run(scheduler.start_gym_playlist())
                break
                
            elif choice == "2":
                print(f"\n⏰ Starting 5 PM gym scheduler...")
                scheduler.schedule_gym_time()
                break
                
            elif choice == "3":
                print("👋 Goodbye! Don't forget your 5 PM workout!")
                break
                
            else:
                print("❌ Invalid choice. Please enter 1, 2, or 3")
                
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break

if __name__ == "__main__":
    main()
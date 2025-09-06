#!/usr/bin/env python3

import argparse
import json
import random
from datetime import datetime, timedelta
from pathlib import Path
import sys


class ChallengeGenerator:
    def __init__(self):
        self.topics_file = Path("topics.json")
        self.used_topics_file = Path("used_topics.json")
        self.topics = self.load_topics()
    
    def load_topics(self):
        """Load topics from JSON file, create initial file if it doesn't exist."""
        if not self.topics_file.exists():
            self.create_initial_topics_file()
        
        try:
            with open(self.topics_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError) as e:
            print(f"Error reading topics file: {e}")
            sys.exit(1)
    
    def create_initial_topics_file(self):
        """Create the initial topics.json file with all available topics."""
        initial_topics = {
            "available_topics": [
                "A song that would be perfect for a karaoke fail",
                "A track that makes you do the most ridiculous dance move",
                "Music you'd play to embarrass your siblings",
                "A song that sounds like your pet's personality",
                "A track you'd use as a comedic movie soundtrack moment",
                "A track that captures the feeling of infinite possibility",
                "Music that perfectly describes your most awkward date",
                "A track you'd use to prank your best friend",
                "A song that sounds like your last group chat conversation",
                "Music that represents your most epic fail",
                "A song that represents your current emotional weather",
                "Music that sounds like the space between certainty and doubt",
                "A song for your morning coffee rage",
                "A track that captures your procrastination mood",
                "A track that represents your snack obsession",
                "A song that sounds like your favorite childhood hiding spot",
                "A song from a TV commercial you can't forget",
                "Music that sounds like your most cringe middle school moment",
                "A track that represents your childhood sugar rush",
                "A song that reminds you of your most ridiculous Halloween costume",
                "Music that sounds like your first attempt at cooking",
                "A song that feels like a secret you've never told anyone",
                "A song for your imaginary road trip with friends",
                "A track you'd play during a zombie apocalypse",
                "Music that sounds like your ultimate revenge playlist",
                "A song for winning an imaginary award",
                "A track that represents your wildest daydream",
                "A song that sounds like your personal mythology",
                "Music that represents the echo of unspoken stories",
                "A song that would be great as a ringtone",
                "Music you'd use to solve an escape room",
                "A track that sounds like your spirit meme",
                "A song you'd play to confuse a time traveler",
                "Music that represents your most random internet search",
                "A song that only makes sense after midnight",
                "A track that sounds like your autocorrect gone wrong",
                "A song you'd play during an epic pillow fight",
                "Music that represents your most chaotic good moment",
                "A song that sounds like the language of your inner world",
                "Music that sounds like the rhythm of your deepest breath",
                "A song that sounds like the concept of potential",
                "A song you'd play while untangling Christmas lights (or any cables)",
                "A song for walking dramatically away from an explosion (in slow motion)"
            ],
            "metadata": {
                "total_original": 43,
                "challenges_run": 0,
                "created": datetime.now().strftime("%Y-%m-%d"),
                "last_updated": datetime.now().strftime("%Y-%m-%d")
            }
        }
        
        try:
            with open(self.topics_file, 'w', encoding='utf-8') as f:
                json.dump(initial_topics, f, indent=2, ensure_ascii=False)
            print(f"Created initial topics file: {self.topics_file}")
        except IOError as e:
            print(f"Error creating topics file: {e}")
            sys.exit(1)
    
    def save_topics(self):
        """Save updated topics back to file."""
        self.topics["metadata"]["last_updated"] = datetime.now().strftime("%Y-%m-%d")
        
        try:
            # Create backup
            if self.topics_file.exists():
                backup_file = self.topics_file.with_suffix('.json.bak')
                self.topics_file.rename(backup_file)
            
            with open(self.topics_file, 'w', encoding='utf-8') as f:
                json.dump(self.topics, f, indent=2, ensure_ascii=False)
        except IOError as e:
            print(f"Error saving topics file: {e}")
            sys.exit(1)
    
    def save_used_topics(self, week_start, selected_topics):
        """Archive used topics to used_topics.json."""
        used_data = {"challenges": []}
        
        if self.used_topics_file.exists():
            try:
                with open(self.used_topics_file, 'r', encoding='utf-8') as f:
                    used_data = json.load(f)
            except (json.JSONDecodeError, IOError):
                pass
        
        used_data["challenges"].append({
            "week_start": week_start.strftime("%Y-%m-%d"),
            "topics": selected_topics
        })
        
        try:
            with open(self.used_topics_file, 'w', encoding='utf-8') as f:
                json.dump(used_data, f, indent=2, ensure_ascii=False)
        except IOError as e:
            print(f"Error saving used topics file: {e}")
    
    def get_next_monday(self, start_date=None):
        """Calculate next Monday or validate provided date is a Monday."""
        if start_date:
            try:
                date = datetime.strptime(start_date, '%Y-%m-%d')
                if date.weekday() != 0:
                    raise ValueError(f"Start date must be a Monday, but {start_date} is a {date.strftime('%A')}")
                return date
            except ValueError as e:
                if "does not match format" in str(e):
                    raise ValueError("Date must be in YYYY-MM-DD format")
                raise
        else:
            today = datetime.now()
            days_until_monday = (7 - today.weekday()) % 7
            if days_until_monday == 0:
                days_until_monday = 7
            return today + timedelta(days=days_until_monday)
    
    def select_random_topics(self, count=5):
        """Randomly select and remove topics from available list."""
        available_count = len(self.topics['available_topics'])
        if available_count < count:
            raise ValueError(f"Not enough topics remaining: {available_count} available, need {count}")
        
        selected = random.sample(self.topics['available_topics'], count)
        
        for topic in selected:
            self.topics['available_topics'].remove(topic)
        
        self.topics["metadata"]["challenges_run"] += 1
        
        return selected
    
    def generate_announcement(self, start_date, topics):
        """Generate the announcement post template."""
        end_date = start_date + timedelta(days=4)
        
        announcement = f"""Hi music club! I'm going to run our 5 day song challenge next week ({start_date.strftime('%m/%d')}-{end_date.strftime('%m/%d')})! 

The rules are simple: 

There's a topic for each day. In that topic's thread, post a [song.link](https://odesli.co/) to your choice of song that fits the theme. 

Songs will be added to a Spotify playlist and I break the songs up into playlists for each day/theme as well. Don't forget you can exclude the list from your taste profile!

Here's this round's themes so you can all start thinking about them, but save them until next week!

Monday - {topics[0]}
Tuesday - {topics[1]}
Wednesday - {topics[2]}
Thursday - {topics[3]}
Friday - {topics[4]}"""
        
        return announcement
    
    def generate_slack_commands(self, start_date, topics):
        """Generate Slack reminder commands."""
        commands = []
        for i, topic in enumerate(topics):
            date = (start_date + timedelta(days=i)).strftime('%Y-%m-%d')
            command = f'/remind #hobby-music "Today\'s song topic: {topic} 🧵" at 09:00am on {date}'
            commands.append(command)
        
        return commands
    
    def create_output_file(self, start_date, announcement, slack_commands):
        """Create the output file with announcement and Slack commands."""
        output_filename = f"challenge_{start_date.strftime('%Y-%m-%d')}.txt"
        output_path = Path(output_filename)
        
        content = "=== ANNOUNCEMENT POST ===\n\n"
        content += announcement
        content += "\n\n=== SLACK REMINDER COMMANDS ===\n\n"
        content += "\n".join(slack_commands)
        content += "\n"
        
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(content)
            return output_path
        except IOError as e:
            print(f"Error creating output file: {e}")
            return None
    
    def show_status(self):
        """Display current status of topics."""
        available = len(self.topics['available_topics'])
        total_original = self.topics['metadata']['total_original']
        challenges_run = self.topics['metadata']['challenges_run']
        
        print("Music Challenge Generator Status")
        print("===============================")
        print(f"Topics remaining: {available}/{total_original}")
        print(f"Challenges run: {challenges_run}")
        print(f"Last updated: {self.topics['metadata']['last_updated']}")
        
        if available < 5:
            print(f"\nWARNING: Only {available} topics remaining - not enough for a full challenge!")
        elif available <= 10:
            print(f"\nNOTE: Running low on topics ({available} remaining)")
    
    def run_challenge(self, start_date=None, preview=False):
        """Run the main challenge generation process."""
        try:
            monday = self.get_next_monday(start_date)
            selected_topics = self.select_random_topics()
            
            print("Music Challenge Generator")
            print("========================")
            print(f"\nSelected topics for week of {monday.strftime('%Y-%m-%d')}:")
            
            days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
            for i, topic in enumerate(selected_topics):
                print(f"✓ {days[i]}: {topic}")
            
            announcement = self.generate_announcement(monday, selected_topics)
            slack_commands = self.generate_slack_commands(monday, selected_topics)
            
            if preview:
                print(f"\nPREVIEW MODE - No files modified")
                print(f"Topics would remain: {len(self.topics['available_topics']) + 5}/{self.topics['metadata']['total_original']}")
                return
            
            self.save_topics()
            self.save_used_topics(monday, selected_topics)
            output_file = self.create_output_file(monday, announcement, slack_commands)
            
            print(f"\nFiles created/updated:")
            if output_file:
                print(f"- {output_file} (announcement and Slack commands)")
            print(f"- {self.topics_file} updated")
            print(f"- {self.used_topics_file} updated")
            
            remaining = len(self.topics['available_topics'])
            total = self.topics['metadata']['total_original']
            print(f"\nTopics remaining: {remaining}/{total}")
            
            if remaining < 5:
                print(f"WARNING: Only {remaining} topics left - not enough for another full challenge!")
            elif remaining <= 10:
                print(f"NOTE: Running low on topics ({remaining} remaining)")
        
        except ValueError as e:
            print(f"Error: {e}")
            sys.exit(1)
        except Exception as e:
            print(f"Unexpected error: {e}")
            sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description='Generate 5-day music challenge topics and announcements')
    parser.add_argument('--start-date', type=str, metavar='YYYY-MM-DD',
                       help='Start date for the challenge (must be a Monday)')
    parser.add_argument('--preview', action='store_true',
                       help='Preview selected topics without saving changes')
    parser.add_argument('--status', action='store_true',
                       help='Show current status of available topics')
    
    args = parser.parse_args()
    
    generator = ChallengeGenerator()
    
    if args.status:
        generator.show_status()
    else:
        generator.run_challenge(start_date=args.start_date, preview=args.preview)


if __name__ == "__main__":
    main()
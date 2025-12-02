import json
import gzip
import random
import re
from collections import defaultdict


class StoryGenerator:
    def __init__(self):
        self.order = 2
        self.chain = defaultdict(list)
    
    def load_model(self, filepath='markov_model.json.gz'):
        print("Loading trained model...")
        
        with gzip.open(filepath, 'rt', encoding='utf-8') as f:
            data = json.load(f)
        
        self.order = data['order']
        
        # Convert back to defaultdict with tuple keys
        self.chain = defaultdict(list)
        for key, words in data['chain'].items():
            state = tuple(key.split('|'))
            self.chain[state] = words
        
        print(f"✓ Model loaded! ({len(self.chain)} states)\n")
    
    def find_seed_state(self, seed_words):
        """Find states containing seed words"""
        seed_words_lower = [w.lower() for w in seed_words]
        
        for seed in seed_words_lower:
            matching_states = [state for state in self.chain.keys() 
                             if seed in state]
            if matching_states:
                return random.choice(matching_states)
        
        return random.choice(list(self.chain.keys()))
    
    def generate_segment(self, start_state, length):
        """Generate text segment from a state"""
        result = list(start_state)
        current_state = start_state
        
        for _ in range(length - len(start_state)):
            if current_state not in self.chain or not self.chain[current_state]:
                break
            
            next_word = random.choice(self.chain[current_state])
            result.append(next_word)
            current_state = tuple(result[-self.order:])
        
        return result
    
    def generate_story_with_heart(self, seed_words, total_length=150):
        """
        Generate story with seed words as the heart/core
        Seeds appear in the middle portion of the story naturally
        """
        seed_words = [w.lower() for w in seed_words]
        
        # Story structure: intro -> heart with seeds -> conclusion
        intro_length = total_length // 4
        heart_length = total_length // 2
        conclusion_length = total_length // 4
        
        result = []
        
        # 1. Introduction (random opening)
        intro_state = random.choice(list(self.chain.keys()))
        result.extend(self.generate_segment(intro_state, intro_length))
        
        # 2. Heart of story - weave in the seed words naturally
        for i, seed in enumerate(seed_words):
            # Find a state with this seed word
            seed_state = self.find_seed_state([seed])
            
            # Generate around this seed
            segment_len = heart_length // len(seed_words)
            segment = self.generate_segment(seed_state, segment_len)
            
            # Add transition if not first seed
            if i > 0 and result:
                # Smooth transition by finding connecting state
                last_words = tuple(result[-self.order:])
                if last_words in self.chain and self.chain[last_words]:
                    # Add a few connecting words
                    for _ in range(3):
                        if last_words in self.chain and self.chain[last_words]:
                            next_word = random.choice(self.chain[last_words])
                            result.append(next_word)
                            last_words = tuple(result[-self.order:])
            
            result.extend(segment)
        
        # 3. Conclusion (wrap up the story)
        if result:
            final_state = tuple(result[-self.order:])
            if final_state in self.chain:
                result.extend(self.generate_segment(final_state, conclusion_length))
        
        return self.format_story(result[:total_length])
    
    def format_story(self, words):
        """Format word list into readable story"""
        story = ' '.join(words)
        
        # Capitalize sentences
        story = '. '.join(s.strip().capitalize() for s in story.split('.'))
        story = '! '.join(s.strip().capitalize() for s in story.split('!'))
        story = '? '.join(s.strip().capitalize() for s in story.split('?'))
        
        # Fix spacing around punctuation
        story = re.sub(r'\s+([.,!?])', r'\1', story)
        
        # Ensure ends with punctuation
        if not story.endswith(('.', '!', '?')):
            story += '.'
        
        return story


def interactive_story_generator():
    """SCRIPT 2: Interactive story generator"""
    print("="*60)
    print("MARKOV CHAIN STORY GENERATOR - INTERACTIVE MODE")
    print("="*60 + "\n")
    
    # Load the trained model
    generator = StoryGenerator()
    try:
        generator.load_model('markov_model.json.gz')
    except FileNotFoundError:
        print("ERROR: Model file not found!")
        print("Please run train_model.py first to train the model.\n")
        return
    
    print("Welcome! I'll generate stories with your 3 words as the heart of the tale.\n")
    
    while True:
        print("-" * 60)
        user_input = input("\nEnter 3 words (or 'quit' to exit): ").strip()
        
        if user_input.lower() in ['quit', 'exit', 'q']:
            print("\nThanks for using the story generator! Goodbye! 👋")
            break
        
        # Parse input
        words = user_input.split()
        
        if len(words) < 1:
            print("Please enter at least 1 word!")
            continue
        
        if len(words) > 3:
            print(f"Using first 3 words: {' '.join(words[:3])}")
            words = words[:3]
        
        # Generate story
        print(f"\n✨ Generating story with: {', '.join(words)}")
        print("Please wait...\n")
        
        story = generator.generate_story_with_heart(words, total_length=150)
        
        print("="*60)
        print("YOUR STORY:")
        print("="*60)
        print(f"\n{story}\n")
        print("="*60)
        
        # Ask if user wants another story
        another = input("\nGenerate another story? (yes/no): ").strip().lower()
        if another not in ['yes', 'y', '']:
            print("\nThanks for using the story generator! Goodbye! 👋")
            break


if __name__ == "__main__":
    interactive_story_generator()
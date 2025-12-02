import pandas as pd
import random
import re
import json
import gzip
from collections import defaultdict


class MarkovChainGenerator:
    def __init__(self, order=2):
        self.order = order
        self.chain = defaultdict(list)
        
    def preprocess_text(self, text):
        text = text.lower()
        text = re.sub(r'[^a-z\s.,!?\']', '', text)
        words = text.split()
        return words
    
    def train(self, csv_path, text_column='text', chunk_size=100000):
        print(f"Training Markov chain (order={self.order}) on {csv_path}...")
        print("This may take a few minutes for large datasets...\n")
        
        total_rows = 0
        
        for chunk in pd.read_csv(csv_path, chunksize=chunk_size):
            for text in chunk[text_column]:
                if pd.isna(text):
                    continue
                    
                words = self.preprocess_text(str(text))
                
                for i in range(len(words) - self.order):
                    state = tuple(words[i:i + self.order])
                    next_word = words[i + self.order]
                    self.chain[state].append(next_word)
                
                total_rows += 1
                
                if total_rows % 1000 == 0:
                    print(f"Processed {total_rows} stories...", end='\r')
        
        print(f"\n\n✓ Training complete!")
        print(f"✓ Processed {total_rows} stories")
        print(f"✓ Total states in chain: {len(self.chain)}")
    
    def save_model(self, filepath='markov_model.json.gz'):
        print(f"\nSaving model (this will be quick)...")
        
        # Convert to JSON-serializable format
        chain_dict = {}
        for state, words in self.chain.items():
            key = '|'.join(state)  # Convert tuple to string
            chain_dict[key] = words
        
        data = {
            'order': self.order,
            'chain': chain_dict
        }
        
        # Save with gzip compression for smaller file size
        with gzip.open(filepath, 'wt', encoding='utf-8') as f:
            json.dump(data, f)
        
        print(f"✓ Model saved to {filepath}")
    
    def load_model(self, filepath='markov_model.json.gz'):
        print(f"Loading model from {filepath}...")
        
        with gzip.open(filepath, 'rt', encoding='utf-8') as f:
            data = json.load(f)
        
        self.order = data['order']
        
        # Convert back to defaultdict with tuple keys
        self.chain = defaultdict(list)
        for key, words in data['chain'].items():
            state = tuple(key.split('|'))
            self.chain[state] = words
        
        print(f"✓ Model loaded!")
        print(f"✓ Total states: {len(self.chain)}")


def train_model():
    """SCRIPT 1: Train the model and save it"""
    print("="*60)
    print("MARKOV CHAIN STORY GENERATOR - TRAINING")
    print("="*60 + "\n")
    
    # Create and train model
    generator = MarkovChainGenerator(order=2)
    generator.train('train.csv')
    
    # Save the trained model
    generator.save_model('markov_model.json.gz')
    
    print("\n" + "="*60)
    print("Training complete! You can now run the story generator.")
    print("="*60)


if __name__ == "__main__":
    train_model()
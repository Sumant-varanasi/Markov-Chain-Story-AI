# Markov Chain Story AI

A Python-based story generator that uses **Markov Chains** to generate creative, context-aware stories. You provide 3 seed words, and the model weaves them into the heart of a uniquely generated story every time.

## How It Works

The project is split into two scripts:

1. **`train_model.py`** — Trains a Markov Chain model on a dataset of stories (CSV format). It builds a probabilistic word-transition chain and saves the trained model as a compressed `.json.gz` file.

2. 2. **`generate_story.py`** — Loads the trained model and runs an interactive CLI where you enter up to 3 words. The generator structures each story into three parts: an introduction, a heart section where your seed words are naturally woven in, and a conclusion.
  
   3. ## Project Structure
  
   4. ```
      Markov-Chain-Story-AI/
      ├── train_model.py       # Train the Markov chain on your dataset
      ├── generate_story.py    # Interactive story generator
      └── markov_model.json.gz # Saved model (generated after training)
      ```

      ## Getting Started

      ### Prerequisites

      ```bash
      pip install pandas
      ```

      ### Step 1: Prepare your dataset

      Place a CSV file named `train.csv` in the project root. It should have a column called `text` containing story/text samples.

      ### Step 2: Train the model

      ```bash
      python train_model.py
      ```

      This reads `train.csv`, builds the Markov chain (order=2), and saves the model to `markov_model.json.gz`.

      ### Step 3: Generate stories

      ```bash
      python generate_story.py
      ```

      You'll be prompted to enter up to 3 words. The model generates a ~150-word story with your words as the thematic core.

      **Example:**
      ```
      Enter 3 words: dragon castle night

      YOUR STORY:
      The old keeper walked slowly through the mist...
      ```

      ## Configuration

      | Parameter | Default | Description |
      |-----------|---------|-------------|
      | `order` | `2` | Number of words used as state (higher = more coherent) |
      | `chunk_size` | `100000` | Rows processed per chunk during training |
      | `total_length` | `150` | Word count of generated story |

      ## Tech Stack

      - **Python 3**
      - - `pandas` — for reading large CSV datasets in chunks
        - - `collections.defaultdict` — for building the Markov chain
          - - `gzip` + `json` — for compressed model serialization
            - - `re` — for text preprocessing
             
              - ## Author
             
              - **Sumant Varanasi** — [GitHub](https://github.com/Sumant-varanasi)

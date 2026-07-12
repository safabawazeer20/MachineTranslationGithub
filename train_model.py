import os
import pickle
import numpy as np
import pandas as pd

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense, TimeDistributed, Bidirectional
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences

# Load datasets
en = pd.read_csv("en.csv", header=None)
fr = pd.read_csv("fr.csv", header=None)

print("English shape:", en.shape)
print("French shape:", fr.shape)


# Text cleaning
en[0] = en[0].str.lower()
fr[0] = fr[0].str.lower()

en[0] = en[0].str.strip()
fr[0] = fr[0].str.strip()


# Create tokenizers
eng_tokenizer = Tokenizer()
eng_tokenizer.fit_on_texts(en[0])

fr_tokenizer = Tokenizer()
fr_tokenizer.fit_on_texts(fr[0])

# Convert sentences to sequences
eng_seq = eng_tokenizer.texts_to_sequences(en[0])
fr_seq = fr_tokenizer.texts_to_sequences(fr[0])

# Find maximum sequence length
max_len = max(
    max(len(seq) for seq in eng_seq),
    max(len(seq) for seq in fr_seq)
)

print("Maximum length:", max_len)

X = pad_sequences(
    eng_seq,
    maxlen=max_len,
    padding="post"
)

y = pad_sequences(
    fr_seq,
    maxlen=max_len,
    padding="post"
)

y = np.array(y)
y = y.reshape(y.shape[0], y.shape[1], 1)

# Build model
model = Sequential()

model.add(
    Embedding(
        input_dim=len(eng_tokenizer.word_index) + 1,
        output_dim=128,
        input_length=X.shape[1]
    )
)

model.add(
    Bidirectional(
        LSTM(256, return_sequences=True)
    )
)

model.add(
    Bidirectional(
        LSTM(256, return_sequences=True)
    )
)

model.add(
    TimeDistributed(
        Dense(
            len(fr_tokenizer.word_index) + 1,
            activation="softmax"
        )
    )
)

model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

model.fit(
    X,
    y,
    epochs=5,
    batch_size=64,
    validation_split=0.2
)
os.makedirs("model", exist_ok=True)

model.save("model/translator.keras")
with open("model/eng_tokenizer.pkl", "wb") as f:
    pickle.dump(eng_tokenizer, f)

with open("model/fr_tokenizer.pkl", "wb") as f:
    pickle.dump(fr_tokenizer, f)

with open("model/max_len.pkl", "wb") as f:
    pickle.dump(max_len, f)

print("All files saved successfully!")
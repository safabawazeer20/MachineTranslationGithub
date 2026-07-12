import pickle
import numpy as np

from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences


# Load trained translation model
model = load_model("model/translator.keras")


# Load English tokenizer
with open("model/eng_tokenizer.pkl", "rb") as f:
    eng_tokenizer = pickle.load(f)


# Load French tokenizer
with open("model/fr_tokenizer.pkl", "rb") as f:
    fr_tokenizer = pickle.load(f)


# Load maximum sequence length
with open("model/max_len.pkl", "rb") as f:
    max_len = pickle.load(f)


# Create dictionary to convert numbers back to French words
reverse_fr = {
    value: key
    for key, value in fr_tokenizer.word_index.items()
}


def translate(sentence):
    """
    Translate English sentence to French
    """

    # Preprocess input
    sentence = sentence.lower().strip()

    # Convert English words to numbers
    seq = eng_tokenizer.texts_to_sequences([sentence])

    # Apply padding
    padded = pad_sequences(
        seq,
        maxlen=max_len,
        padding="post"
    )

    # Get model prediction
    prediction = model.predict(padded)

    # Choose words with highest probability
    predicted_ids = np.argmax(prediction[0], axis=-1)

    # Convert numbers back to French words
    result = []

    for idx in predicted_ids:
        if idx in reverse_fr:
            result.append(reverse_fr[idx])

    return " ".join(result)
if __name__ == "__main__":
    print(translate("weather is nice"))
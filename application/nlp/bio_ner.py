from transformers import pipeline

ner = pipeline("ner", model="dslim/bert-base-NER", aggregation_strategy="simple")

def extract_entities(text):
    """
    Extract named entities from the given text using a pre-trained NER model.
    Args:
        text (str): The input text from which to extract entities.
    Returns:    
        dict: A dictionary where keys are entity labels and values are lists of corresponding entity values.
    """

    if not text or not isinstance(text, str):

        raise ValueError("Input text must be a non-empty string")
    
    entities = ner(text)
    result = {}
    
    for entity in entities:

        label = entity["entity_group"]
        value = entity["word"]
        result.setdefault(label, []).append(value)
        
    return result


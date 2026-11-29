def count_words(text: str) -> int:
  """Count the number of words in a text."""
  return len(text.split())

def reverse_text(text: str) -> str:
  """Return text in reverse order."""
  return text[::-1]

def count_characters(text: str) -> int:
  """Count all characters, including spaces."""
  return len(text)

def uses_only(word: str, available: str) -> bool:
    # Add your code here
  tat_ca_deu_co_ = True
  word = word.lower()
  available = available.lower()
  for ky_tu in word:
    if ky_tu not in available:
      return False
      break
    
  return True

def uses_all(word: str, required: str) -> bool:
    # Add your code here
  tat_ca_deu_co = True
  word = word.lower()
  required = required.lower()
  for ky_tu in required:
    if ky_tu not in word:
      return False
      break
    
  return True
    

word = input()
letters = input()
print(uses_only(word, letters))
print(uses_all(word, letters))
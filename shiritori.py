class Shiritori:
  def __init__(self, words, game_over):
    self.words = words
    self.game_over = game_over
  def play(self, word):
    last_word = self.words[-1]
    if word[0] == last_word[-1]:
      self.words.append(word)
      return self.words
    else:
      self.game_over = True
      return "game over"
  def restart(self):
    self.words = []
    self.game_over = False
    return "game restarted"
my_shiritori = Shiritori(["era"], False)

print(my_shiritori.play("apple"))
print(my_shiritori.play("ear"))
print(my_shiritori.play("rhino")) 
print(my_shiritori.play("corn")) 

# Corn does not start with an "o".

print(my_shiritori.words)

# Words should be accessible.

print(my_shiritori.restart())
my_shiritori.words.append("trash")
print(my_shiritori.words)

# Words list should be set back to empty.

print(my_shiritori.play("hostess"))
print(my_shiritori.play("stash"))
print(my_shiritori.play("hostess"))

# Words cannot have already been said.
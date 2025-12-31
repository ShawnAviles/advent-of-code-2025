"""
The safe has a dial with only an arrow on it

around the dial are the numbers 0 through 99 in order.
- inclusive

As you turn the dial, it makes a small click noise as it reaches each number.

The attached document (your puzzle input) contains a sequence of rotations, one per line
- txt file that needs to be read, per line

A rotation starts with an L or R 
- left (toward lower numbers)
- right (toward higher numbers)
- distance value which indicates how many clicks the dial should be rotated in that direction.
- turning the dial left from 0 -> 99. turning the dial right from 99 -> 0
- START AT 50 - default value

Example
- dial at 11, R8 -> moves the dial to 19
- dial at 5, L10 -> moves the dial to 95

Input: 
output: # of times (number) the dial is left pointing at 0 after any rotation in the sequence

Observations:
- input is list of moves from txt file
- input 
- output integer of times we see 0

Approach:
- brute force - iterate through moves -> recreate each while tracking current dial position -> increment counter for 0's
- moves >100 - we can mod 100 since it is the same after the turn
- can this be improved? to where it can be done even easierly?
- sliding window? - going to work on brute force and see if any patterns appear
"""
import math

def readInputFile(fileName):
  instructions = []
  
  with open(fileName) as file:
    instructions = [line.rstrip() for line in file]
  
  return instructions

# number of times the dial is left pointing at 0 after any rotation in the sequence
def getSafePasswordPart1(moves):
  numZeros, dialPos = 0, 50
  
  # iterate through moves
  for move in moves:
    # extract move info
    direction = move[0] # L or R
    turn = int(move[1:]) % 100 # number 0-99
    
    # get new dial position
    sign = -1 if direction == "L" else 1
    dialPos = (dialPos + turn * sign) % 100
    
		# increment counter
    if (dialPos == 0): numZeros += 1
  
  # increment counter for 0
  return numZeros

# number of times the dial is left pointing at 0 after any rotation in the sequence
def getSafePasswordPart2(moves):
  numZeros, dialPos = 0, 50
  lastWasZero = False
  
  # iterate through moves
  for move in moves:
    # extract move info
    direction = move[0] # L or R
    turn = int(move[1:]) # number 0-99
      
    # handle if turn passed by zero (multiples of 100)
    numZeros += turn // 100
    turn %= 100
    
    # get new dial position
    sign = -1 if direction == "L" else 1
    dialPos = (dialPos + turn * sign)
    
    # check if passed zero
    if dialPos < 0 or dialPos > 100:
      numZeros += 0 if lastWasZero else 1
    
    dialPos %= 100
    
		# increment counter
    if (dialPos == 0):
      numZeros += 1
      lastWasZero = True
    else:
      lastWasZero = False
  
  # increment counter for 0
  return numZeros


def main():
  example = [
		"L68",
		"L30",
		"R48",
		"L5",
		"R60",
		"L55",
		"L1",
		"L99",
		"R14",
		"L82"
	]
  instructions = readInputFile('input.txt')
  
  # part 1
  print("Part 1")
  correctPassword = getSafePasswordPart1(instructions)
  correctPassword2 = getSafePasswordPart1(example)
  
  print(f"Correct Password (actual): {correctPassword}")
  print(f"Correct Password (example): {correctPassword2}")

  print("\nPart 2")
  correctPassword3 = getSafePasswordPart2(instructions)
  correctPassword4 = getSafePasswordPart2(example)

  print(f"Correct Password (actual): {correctPassword3}")
  print(f"Correct Password (example): {correctPassword4}")
  

main()
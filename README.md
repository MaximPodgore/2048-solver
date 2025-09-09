# 2048 AI with Expectimax 

An AI-powered version of the classic game **2048**, built using the **Expectimax search algorithm**.  
This project explores game tree search, probabilistic outcomes, and heuristics to create a strong AI player.

---

##  Features
- Play manually with arrow keys, or let the AI take over with **Enter**.
- AI models the game as:
  - **Player (max node)**: chooses moves.
  - **Computer (chance node)**: randomly spawns tiles.
- Depth-3 expectimax game tree for decision making.
- Test suite with **15 game states** to verify AI correctness.
- Optional **extra credit mode** with stronger heuristics to push for the **2048 tile**.

---

## Performance
- Depth-3 AI reliably reaches **512 tiles**.
- Scores of **5,000+** are common.
- With improved heuristics, the AI can push toward **20,000+ scores**.

---

## 🕹️Controls
- `Arrow Keys`: Play manually  
- `Enter`: Start/stop AI  
- `r`: Restart  
- `u`: Undo  
- `3`–`7`: Change board size  
- `g`: Toggle grayscale  
- `e`: Toggle extra credit AI  

---

## Usage
Setup conda and then run the game:
```bash
conda create -n twentyFortyEight python=3.10
conda activate twentyFortyEight
pip install pygame
python main.py
```
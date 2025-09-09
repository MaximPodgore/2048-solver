from __future__ import absolute_import, division, print_function
import copy, random
from game import Game

MOVES = {0: 'up', 1: 'left', 2: 'down', 3: 'right'}
MAX_PLAYER, CHANCE_PLAYER = 0, 1 

# Tree node. To be used to construct a game tree. 
class Node: 
    # Recommended: do not modify this __init__ function
    def __init__(self, state, player_type):
        self.state = (state[0], state[1])

        # to store a list of (direction, node) tuples
        self.children = []

        self.player_type = player_type

    # returns whether this is a terminal state (i.e., no children)
    def is_terminal(self):
        return self.simulator.game_over()

# AI agent. Determine the next move.
class AI:
    # Recommended: do not modify this __init__ function
    def __init__(self, root_state, search_depth=3): 
        self.root = Node(root_state, MAX_PLAYER)
        self.search_depth = search_depth
        self.simulator = Game(*root_state)

    # (Hint) Useful functions: 
    # self.simulator.current_state, self.simulator.set_state, self.simulator.move

    # TODO: build a game tree from the current node up to the given depth
    def build_tree(self, node = None, depth = 0):
        if depth == 3:
            if node == MAX_PLAYER:
                current, score = self.simulator.current_state();
                open = current.get_open_tiles();
                # initialize directional sums
                nSum,wSum, eSum, sSum = 0, 0, 0, 0;
                numTiles = len(open);
                while open:
                    tile = random.choice(open)
                    current.place_tile(tile, 2)
                    open.remove(tile)
                    for direction in range(4):
                        new = current.copy()
                        if new.move(direction):
                            nSum += self.expectimax(new);
                            wSum += self.expectimax(new);
                            eSum += self.expectimax(new);
                            sSum += self.expectimax(new);
                maxSum = max(nSum, wSum, eSum, sSum);
                if (maxSum == nSum):
                    return (0, maxSum/numTiles);
                elif (maxSum == eSum):
                    return (1, maxSum/numTiles);
                elif (maxSum == sSum):
                    return (2, maxSum/numTiles);
                else:
                    return (3, maxSum/numTiles);

    # TODO: expectimax calculation.
    # Return a (best direction, expectimax value) tuple if node is a MAX_PLAYER
    # Return a (None, expectimax value) tuple if node is a CHANCE_PLAYER
    def expectimax(self, node = None):
        current, score = self.simulator.current_state();
        open = current.get_open_tiles();
        # initialize directional sums
        nSum,wSum, eSum, sSum = 0, 0, 0, 0;
        numTiles = len(open);
        while open:
            tile = random.choice(open)
            current.place_tile(tile, 2)
            open.remove(tile)
            for direction in range(4):
                new = current.copy()
                if new.move(direction):
                    nSum += self.simulator.score(new);
                    wSum += self.simulator.score(new);
                    eSum += self.simulator.score(new);
                    sSum += self.simulator.score(new);
        
        if(node == MAX_PLAYER):
            maxSum = max(nSum, wSum, eSum, sSum);
            if (maxSum == nSum):
                return (0, maxSum/numTiles);
            elif (maxSum == eSum):
                return (1, maxSum/numTiles);
            elif (maxSum == sSum):
                return (2, maxSum/numTiles);
            else:
                return (3, maxSum/numTiles);
        else:
            return (None, (nSum + wSum + eSum + sSum)/(4*numTiles));

    # Return decision at the root
    def compute_decision(self):
        self.build_tree(self.root, self.search_depth)
        direction, _ = self.expectimax(self.root)
        return direction

    # TODO (optional): implement method for extra credits
    def compute_decision_ec(self):
        return random.randint(0, 3)


# Dungeon Escape
It is a search-based AI system made of goal-based and utility-based agents.
| Part | Type of AI | Why |
| --- | --- | --- |
| Hint (BFS) | Uninformed search | Explores level by level with no estimate of where the goal is |
| Hunter (A*) | Goal-based agent using informed search | Aims to reach you, guided by Manhattan distance |
| Guardian (minimax) | Utility-based agent using adversarial search | Scores outcomes and picks the best one, assuming you play your best |

## Gameplay
You start in a walled grid dungeon with three objectives:

1. **Reach the Guardian** without getting caught by the **Hunter**.
2. **Win or draw the Tic-Tac-Toe duel** against the Guardian (you play `X`, Guardian plays `O`) to claim the key. Losing or closing the duel resets both you and the Hunter to your starting positions.
3. **Escape through the Exit** once unlocked.

- **Hunter pacing:** The Hunter moves on 2 out of every 3 turns, so it can be outrun with smart routing.
- **Hints:** You have **3 hints** per run. Each hint highlights the shortest path to your current objective (Guardian before the key, Exit after) while avoiding the Hunter's current tile.

## Screenshots
| Dungeon Exploration | Guardian Duel |
| --- | --- |
| ![Dungeon Gameplay](screenshots/dungeon.png) | ![Guardian Duel](screenshots/duel.png) |

| Victory | Game Over |
| --- | --- |
| ![You Won](screenshots/won.png) | ![Game Over](screenshots/game_over.png) |


## Controls
| Input | Action |
| --- | --- |
| `W` `A` `S` `D` or Arrow Keys | Move up, left, down, right |
| `H` or **Hint** button | Highlight shortest safe path (3 per game) |
| `R` or **Restart** button | Reset the current game |
| Left Click (in duel) | Place `X` on the 3×3 Tic-Tac-Toe board |

## Requirements & Running
- **Python** with `tkinter` (standard library; no external packages required).

Run the game from the project root:
```bash
python main.py
```


## Sprites

### Environment, Items & Duel Marks
| Floor | Wall | Exit (Locked) | Exit (Open) | Hint | Player Mark (`X`) | Guardian Mark (`O`) |
| :---: | :---:  | :---: | :---: | :---: | :---: | :---: |
| ![floor](sprites/floor.png) | ![wall](sprites/wall.png) |![exit_locked](sprites/exit_locked.png) | ![exit_open](sprites/exit_open.png) | ![hint](sprites/hint.png) | ![x](sprites/x.png) | ![o](sprites/o.png) |

### Player (`sprites/player/`)
| Default | Up | Down | Left | Right |
| :---: | :---: | :---: | :---: | :---: |
| ![player](sprites/player/player.png) | ![player_up](sprites/player/player_up.png) | ![player_down](sprites/player/player_down.png) | ![player_left](sprites/player/player_left.png) | ![player_right](sprites/player/player_right.png) |

### Hunter (`sprites/hunter/`)
| Default | Up | Down | Left | Right |
| :---: | :---: | :---: | :---: | :---: |
| ![hunter](sprites/hunter/hunter.png) | ![hunter_up](sprites/hunter/hunter_up.png) | ![hunter_down](sprites/hunter/hunter_down.png) | ![hunter_left](sprites/hunter/hunter_left.png) | ![hunter_right](sprites/hunter/hunter_right.png) |

### Guardian (`sprites/`)
| Default |
| :---: |
| ![guardian](sprites/guardian.png) |

# Enhanced Snake Game with PyGame

A visually stunning snake game with modern graphics, smooth animations, and polished UI.

## Features

### 🎨 Visual Enhancements
- **Modern Dark Theme**: Sleek dark background with subtle grid
- **Gradient Snake**: Snake body has gradient coloring from head to tail
- **Pulsing Food**: Food items pulse with a glowing effect
- **Particle Effects**: Movement particles and food collection explosions
- **Rounded Corners**: Smooth, rounded design for all game elements
- **Smooth Animations**: 60 FPS animations for fluid gameplay

### 🎮 Gameplay Features
- **WASD & Arrow Controls**: Multiple control schemes
- **Screen Wrap**: Snake wraps around screen edges
- **Progressive Difficulty**: Speed increases as snake grows
- **Pause Function**: Press P to pause/resume
- **High Score Tracking**: Automatically saves and loads high scores
- **Modern UI Panel**: Game stats and controls displayed on the right

### 🖥️ Technical Features
- **Responsive Design**: Fixed 900x700 window with clean layout
- **Smooth Movement**: Time-based movement for consistent gameplay
- **Visual Feedback**: Clear game state indicators (Playing/Paused/Game Over)
- **Error Handling**: Graceful handling of file operations

## Controls

- **W / ↑** - Move Up
- **S / ↓** - Move Down  
- **A / ←** - Move Left
- **D / →** - Move Right
- **P** - Pause/Resume Game
- **R** - Restart Game (when game over)
- **Q / ESC** - Quit Game

## How to Run

### Option 1: Run Enhanced Version
```
python snake_game_enhanced.py
```

### Option 2: Run Basic Version
```
python snake_game.py
```

### Option 3: Use Batch Files
- `run_enhanced.bat` - Enhanced version
- `run.bat` - Basic version

## Requirements

- Python 3.6+
- PyGame 2.5.2+

Install dependencies:
```
pip install pygame
```

## Game Mechanics

1. **Objective**: Control the snake to eat food and grow as long as possible
2. **Scoring**: +10 points for each food item eaten
3. **Game Over**: Colliding with yourself ends the game
4. **Speed**: Game speed increases slightly with each food eaten
5. **High Score**: Automatically saved to `highscore.txt`

## Visual Elements

- **Snake Head**: Bright green with white highlight
- **Snake Body**: Gradient green that fades toward tail
- **Food**: Red with pulsing glow and shine effect
- **Background**: Dark space-themed with subtle grid
- **UI Panel**: Dark sidebar with game stats and controls
- **Particles**: Yellow/orange/purple particles for movement and effects

## Development

The enhanced version includes:
- Object-oriented design with separate classes
- Time-based animation system
- Particle system for visual effects
- Modern UI components
- File I/O for high score persistence

Enjoy the game!
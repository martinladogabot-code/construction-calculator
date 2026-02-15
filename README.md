# 🏗️ Construction Calculator

A simple Python application that calculates how many bricks you need for a wall based on wall dimensions and brick size.

## Features

- 📐 Calculate bricks needed for any wall size
- 🧱 Multiple standard brick sizes (UK, US, Metric)
- 📊 Accounts for mortar joints and waste
- 🖥️ Interactive mode or command-line usage
- 📈 Detailed breakdown of calculations

## Installation

```bash
git clone https://github.com/martinladogabot-code/construction-calculator.git
cd construction-calculator
```

No additional dependencies required - uses only Python standard library!

## Usage

### Interactive Mode

Run without arguments for interactive prompts:

```bash
python brick_calculator.py
```

### Command Line Mode

```bash
python brick_calculator.py --height 2.5 --width 5.0 --brick standard
```

### Options

| Option | Short | Description | Default |
|--------|-------|-------------|---------|
| `--height` | `-H` | Wall height in meters | Required (or use -i) |
| `--width` | `-W` | Wall width in meters | Required (or use -i) |
| `--brick` | `-b` | Brick type (see below) | standard |
| `--mortar` | `-m` | Mortar joint thickness in mm | 10 |
| `--waste` | | Waste percentage | 5 |
| `--interactive` | `-i` | Interactive mode | False |

### Available Brick Types

| Type | Dimensions (L×W×H) | Region |
|------|-------------------|--------|
| `standard` | 215×102.5×65 mm | UK |
| `metric` | 190×90×90 mm | Europe |
| `modular` | 194×92×57 mm | US |
| `jumbo` | 194×92×70 mm | US |
| `roman` | 194×92×44 mm | US |
| `norman` | 295×92×57 mm | US |

## Examples

### Example 1: Standard UK Brick Wall

```bash
python brick_calculator.py --height 2.5 --width 4.0 --brick standard
```

Output:
```
==================================================
🏗️  CONSTRUCTION CALCULATOR - BRICK WALL
==================================================

📐 Wall Dimensions:
   Height: 2.5 m
   Width: 4.0 m
   Area: 10.00 m²

🧱 Brick Specifications:
   Size: 215×102.5×65 mm
   Mortar joint: 10.0 mm

📊 Calculation:
   Bricks per row: 17.39
   Number of rows: 36.76
   Base bricks: 639
   Waste allowance: 5%
   Waste bricks: 32

✅ TOTAL BRICKS NEEDED: 671
==================================================
```

### Example 2: Custom Wall with Metric Bricks

```bash
python brick_calculator.py -H 3.0 -W 6.5 -b metric -m 12 --waste 10
```

### Example 3: Interactive Mode

```bash
python brick_calculator.py -i
```

## How It Works

1. **Input**: Wall dimensions (height × width in meters)
2. **Brick Selection**: Choose from standard sizes or enter custom dimensions
3. **Mortar Joint**: Accounts for mortar thickness (default 10mm)
4. **Calculation**:
   - Converts wall dimensions to millimeters
   - Calculates effective brick size including mortar
   - Determines bricks per row and number of rows
   - Adds waste allowance (default 5%)
5. **Output**: Total bricks needed with detailed breakdown

## Formula

```
Bricks per row = Wall width (mm) / (Brick length + Mortar joint)
Number of rows = Wall height (mm) / (Brick height + Mortar joint)
Total bricks = Bricks per row × Number of rows
With waste = Total bricks × (1 + Waste percentage/100)
```

## Use Cases

- 🏠 Home renovation projects
- 🏢 Construction site planning
- 📋 Material ordering
- 💰 Cost estimation
- 📐 DIY wall building

## License

MIT License - Free to use for personal and commercial projects.

## Contributing

Feel free to submit issues and enhancement requests!

---

Built with Python 🐍 for construction professionals and DIY enthusiasts.

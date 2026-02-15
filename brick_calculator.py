#!/usr/bin/env python3
"""
Construction Calculator - Brick Wall Calculator

Calculates how many bricks are needed for a wall based on:
- Wall height and width (in meters)
- Brick size (standard sizes or custom)
- Mortar joint thickness
"""

import argparse
from dataclasses import dataclass
from typing import Tuple


@dataclass
class BrickSize:
    """Represents brick dimensions in millimeters"""
    length: float  # mm
    width: float   # mm  
    height: float  # mm
    
    def __str__(self):
        return f"{self.length}×{self.width}×{self.height} mm"


# Standard brick sizes
STANDARD_BRICKS = {
    "standard": BrickSize(215, 102.5, 65),      # UK standard
    "metric": BrickSize(190, 90, 90),           # Metric standard
    "modular": BrickSize(194, 92, 57),          # US modular
    "jumbo": BrickSize(194, 92, 70),            # US jumbo
    "roman": BrickSize(194, 92, 44),            # US roman
    "norman": BrickSize(295, 92, 57),           # US norman
}


def calculate_bricks(
    wall_height_m: float,
    wall_width_m: float,
    brick: BrickSize,
    mortar_joint_mm: float = 10.0,
    waste_percentage: float = 5.0
) -> dict:
    """
    Calculate number of bricks needed for a wall.
    
    Args:
        wall_height_m: Wall height in meters
        wall_width_m: Wall width in meters
        brick: BrickSize object with dimensions
        mortar_joint_mm: Mortar joint thickness in mm (default 10mm)
        waste_percentage: Waste allowance percentage (default 5%)
    
    Returns:
        Dictionary with calculation results
    """
    # Convert wall dimensions to mm
    wall_height_mm = wall_height_m * 1000
    wall_width_mm = wall_width_m * 1000
    
    # Calculate effective brick dimensions including mortar
    effective_length = brick.length + mortar_joint_mm
    effective_height = brick.height + mortar_joint_mm
    
    # Calculate bricks per row (stretcher bond)
    bricks_per_row = wall_width_mm / effective_length
    
    # Calculate number of rows
    num_rows = wall_height_mm / effective_height
    
    # Total bricks needed
    total_bricks = bricks_per_row * num_rows
    
    # Add waste allowance
    waste_factor = 1 + (waste_percentage / 100)
    bricks_with_waste = total_bricks * waste_factor
    
    # Round up to whole bricks
    bricks_needed = int(bricks_with_waste) + (1 if bricks_with_waste % 1 > 0 else 0)
    
    return {
        "wall_height_m": wall_height_m,
        "wall_width_m": wall_width_m,
        "wall_area_m2": wall_height_m * wall_width_m,
        "brick_size": str(brick),
        "mortar_joint_mm": mortar_joint_mm,
        "bricks_per_row": round(bricks_per_row, 2),
        "num_rows": round(num_rows, 2),
        "base_bricks": round(total_bricks, 0),
        "waste_percentage": waste_percentage,
        "bricks_needed": bricks_needed,
        "waste_bricks": bricks_needed - round(total_bricks, 0)
    }


def print_results(results: dict):
    """Print calculation results in a formatted way"""
    print("\n" + "="*50)
    print("🏗️  CONSTRUCTION CALCULATOR - BRICK WALL")
    print("="*50)
    print(f"\n📐 Wall Dimensions:")
    print(f"   Height: {results['wall_height_m']} m")
    print(f"   Width: {results['wall_width_m']} m")
    print(f"   Area: {results['wall_area_m2']:.2f} m²")
    
    print(f"\n🧱 Brick Specifications:")
    print(f"   Size: {results['brick_size']}")
    print(f"   Mortar joint: {results['mortar_joint_mm']} mm")
    
    print(f"\n📊 Calculation:")
    print(f"   Bricks per row: {results['bricks_per_row']}")
    print(f"   Number of rows: {results['num_rows']}")
    print(f"   Base bricks: {int(results['base_bricks'])}")
    print(f"   Waste allowance: {results['waste_percentage']}%")
    print(f"   Waste bricks: {int(results['waste_bricks'])}")
    
    print(f"\n✅ TOTAL BRICKS NEEDED: {results['bricks_needed']}")
    print("="*50 + "\n")


def interactive_mode():
    """Run in interactive mode with user prompts"""
    print("\n🏗️  Construction Calculator - Brick Wall Calculator\n")
    
    # Get wall dimensions
    height = float(input("Enter wall height (meters): "))
    width = float(input("Enter wall width (meters): "))
    
    # Show brick options
    print("\nSelect brick type:")
    for i, (name, brick) in enumerate(STANDARD_BRICKS.items(), 1):
        print(f"  {i}. {name.capitalize()}: {brick}")
    print(f"  {len(STANDARD_BRICKS) + 1}. Custom size")
    
    choice = int(input("\nEnter choice (number): "))
    
    if 1 <= choice <= len(STANDARD_BRICKS):
        brick = list(STANDARD_BRICKS.values())[choice - 1]
    else:
        print("\nEnter custom brick dimensions (mm):")
        length = float(input("  Length: "))
        width_b = float(input("  Width: "))
        height_b = float(input("  Height: "))
        brick = BrickSize(length, width_b, height_b)
    
    # Get mortar joint thickness
    mortar = float(input("\nEnter mortar joint thickness (mm) [default 10]: ") or "10")
    
    # Get waste percentage
    waste = float(input("Enter waste percentage [default 5%]: ") or "5")
    
    # Calculate
    results = calculate_bricks(height, width, brick, mortar, waste)
    print_results(results)
    
    return results


def main():
    parser = argparse.ArgumentParser(
        description='Calculate bricks needed for a wall'
    )
    parser.add_argument('--height', '-H', type=float, help='Wall height in meters')
    parser.add_argument('--width', '-W', type=float, help='Wall width in meters')
    parser.add_argument('--brick', '-b', choices=list(STANDARD_BRICKS.keys()),
                       default='standard', help='Brick type')
    parser.add_argument('--mortar', '-m', type=float, default=10.0,
                       help='Mortar joint thickness in mm (default: 10)')
    parser.add_argument('--waste', type=float, default=5.0,
                       help='Waste percentage (default: 5)')
    parser.add_argument('--interactive', '-i', action='store_true',
                       help='Run in interactive mode')
    
    args = parser.parse_args()
    
    # Interactive mode
    if args.interactive or (args.height is None or args.width is None):
        interactive_mode()
        return
    
    # Command line mode
    brick = STANDARD_BRICKS[args.brick]
    results = calculate_bricks(
        args.height, args.width, brick, args.mortar, args.waste
    )
    print_results(results)


if __name__ == '__main__':
    main()

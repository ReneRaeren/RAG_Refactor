#!/usr/bin/env python3
"""
Remove base64-encoded images from markdown files to create pruned versions.
This makes the files more readable and reduces token consumption.
"""

import re
import sys
from pathlib import Path


def prune_markdown_images(input_file: Path, output_file: Path = None):
    """
    Remove base64-encoded images from a markdown file.
    
    Args:
        input_file: Path to input markdown file
        output_file: Path to output file (defaults to input_file with _pruned suffix)
    """
    if output_file is None:
        output_file = input_file.parent / f"{input_file.stem}_pruned.md"
    
    # Read the input file
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Pattern to match base64 images: ![Image](data:image/...;base64,...)
    # This matches from ![Image]( to the closing )
    pattern = r'!\[Image\]\(data:image/[^;]+;base64,[^\)]+\)'
    
    # Count how many images we're removing
    images_found = len(re.findall(pattern, content))
    
    # Replace with a placeholder
    pruned_content = re.sub(pattern, '[IMAGE REMOVED]', content)
    
    # Write the pruned content
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(pruned_content)
    
    # Calculate size reduction
    original_size = len(content)
    pruned_size = len(pruned_content)
    reduction_pct = ((original_size - pruned_size) / original_size * 100) if original_size > 0 else 0
    
    print(f"Processed: {input_file.name}")
    print(f"  Images removed: {images_found}")
    print(f"  Size reduction: {reduction_pct:.1f}% ({original_size:,} -> {pruned_size:,} bytes)")
    print(f"  Output: {output_file}")
    
    return images_found, original_size, pruned_size


def main():
    if len(sys.argv) < 2:
        print("Usage: python prune_md_images.py <markdown_file> [output_file]")
        print("   or: python prune_md_images.py <directory>  (processes all .md files)")
        sys.exit(1)
    
    input_path = Path(sys.argv[1])
    
    if input_path.is_file():
        # Process single file
        output_path = Path(sys.argv[2]) if len(sys.argv) > 2 else None
        prune_markdown_images(input_path, output_path)
    
    elif input_path.is_dir():
        # Process all .md files in directory
        md_files = list(input_path.glob("*.md"))
        if not md_files:
            print(f"No .md files found in {input_path}")
            sys.exit(1)
        
        total_images = 0
        total_original = 0
        total_pruned = 0
        
        for md_file in md_files:
            images, orig_size, pruned_size = prune_markdown_images(md_file)
            total_images += images
            total_original += orig_size
            total_pruned += pruned_size
            print()
        
        print("="*60)
        print("SUMMARY:")
        print(f"  Files processed: {len(md_files)}")
        print(f"  Total images removed: {total_images}")
        print(f"  Total size reduction: {((total_original - total_pruned) / total_original * 100):.1f}%")
        print(f"  Original size: {total_original:,} bytes")
        print(f"  Pruned size: {total_pruned:,} bytes")
    
    else:
        print(f"Error: {input_path} is neither a file nor a directory")
        sys.exit(1)


if __name__ == "__main__":
    main()

